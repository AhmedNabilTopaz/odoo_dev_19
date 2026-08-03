# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models
import logging
_logger = logging.getLogger(__name__)

class WkSkeleton(models.TransientModel):
    _inherit = "wk.skeleton"

    @api.model
    def set_source_order_shipped(self, orderId, sourceCode, shipVals):
        """Ship the order in Odoo via requests from XML-RPC
        @param orderId: Odoo Order ID
        @param sourceCode: Magento source code
        @param shipVals: Shipping products data containing product_id and qty
        @param context: Mandatory Dictionary with key 'ecommerce' to identify the request from E-Commerce
        @return:  A dictionary of status and status message of transaction"""

        status = True
        ctx = dict(self.env.context or {})
        instance_id = ctx.get('instance_id')
        status_message = "Order Successfully Shipped."
        try:
            saleObj = self.env['sale.order'].browse(orderId)
            backOrderModel = self.env['stock.backorder.confirmation']
            if saleObj.state == 'draft':
                self.confirm_odoo_order([orderId])
            if saleObj.picking_ids:
                location_id = self.env['magento.source'].search(
                    [('instance_id', '=', instance_id), ('mage_source_code', '=', sourceCode)], limit=1).location_id.id
                for pickingObj in saleObj.picking_ids.filtered(
                        lambda p: p.picking_type_code == 'outgoing' and p.state != 'done'):
                    ctx['active_id'] = pickingObj.id
                    ctx['picking_id'] = pickingObj.id
                    pickingObj.action_assign()
                    for packObj in pickingObj.move_ids:
                        if packObj.product_uom_qty > 0:
                            qtyShip = [
                                ship['product_qty'] for ship in shipVals if ship['product_id'] == packObj.product_id.id]
                            packObj.write(
                                {'quantity': qtyShip[0], 'location_id': location_id or packObj.location_id.id})
                        else:
                            packObj.unlink()
                    if pickingObj._check_backorder():
                        ctx['button_validate_picking_ids'] = pickingObj.ids
                        backorderObj = backOrderModel.create(
                            {'pick_ids': [(4, pickingObj.id)]})
                        backorderObj.with_context(ctx).process()
                    else:
                        if instance_id:
                            instance_obj = self.env['connector.instance'].browse(
                                instance_id)
                            sms_obj = self.env['confirm.stock.sms'].create(
                                {'pick_ids': [(6, 0, [pickingObj.id])]})
                            if instance_obj.sms_notify:
                                sms_obj.send_sms()
                            else:
                                sms_obj.dont_send_sms()
                        pickingObj.with_context(
                            **{'skip_sms': True}).button_validate()
                    self.with_context(ctx).set_extra_values()
        except Exception as e:
            status = False
            status_message = "Error in Delivering Order: %s" % str(e)
            _logger.info('## Exception set_source_order_shipped(%s) : %s' % (
                orderId, status_message), exc_info=True)
        finally:
            return {
                'status_message': status_message,
                'status': status
            }
