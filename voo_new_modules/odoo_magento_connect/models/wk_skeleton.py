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
    _description = "Skeleton for all XML RPC imports in Odoo"

    @api.model
    def get_ecomm_href(self, getcommtype=False):
        href_list = super(WkSkeleton, self).get_ecomm_href(getcommtype)
        href_list = {}
        if getcommtype == 'magento2':
            href_list = {
                'user_guide': 'https://webkul.com/blog/odoo-bridge-for-magento-v2',
                'rate_review': 'https://store.webkul.com/Odoo-Bridge-For-Magento2.html',
                'extension': 'https://store.webkul.com/Magento-2/Odoo-ERP.html',
                'name': 'MAGENTO',
                'short_form': 'MOB',
                'img_link': '/odoo_magento_connect/static/src/img/magento-logo.png'
            }
        return href_list

    @api.model
    def set_order_partial_shipped(self, orderId, prodData):
        """Ship the order in Odoo via requests from XML-RPC
        @param orderId: Odoo Order ID
        @param prodData: A dictionary contains product id and qty
        @param context: Mandatory Dictionary with key 'ecommerce' to identify the request from E-Commerce
        @return:  A dictionary of status and status message of transaction"""

        ctx = dict(self.env.context or {})
        _logger.info('========== ctx -- %r ========', ctx)
        ship_number = ctx.get('ship_number', False)
        instance_id = ctx.get('instance_id', False)
        status = True
        status_message = "Order Successfully Shipped."
        try:
            saleObj = self.env['sale.order'].browse(orderId)
            backOrderModel = self.env['stock.backorder.confirmation']
            if saleObj.state == 'draft':
                self.with_context(ctx).confirm_odoo_order([orderId])
            if saleObj.picking_ids:
                for npicking_obj in saleObj.picking_ids:
                    if ship_number == npicking_obj.ecomm_shipment:
                        if npicking_obj.state == 'done':
                            return {
                                'status_message': 'Shipment Already Created',
                                'status': status
                            }
                        else:
                            npicking_obj.with_context(
                                **{'skip_sms': True}).button_validate()
                            return {
                                'status_message': 'Shipment Already Created',
                                'status': status
                            }
                for pickingObj in saleObj.picking_ids.filtered(
                        lambda pickingObj: pickingObj.picking_type_code == 'outgoing' and pickingObj.state != 'done'):
                    backorder = False
                    ctx['active_id'] = pickingObj.id
                    ctx['picking_id'] = pickingObj.id

                    productList = []
                    for pid in prodData.keys():
                        productList.append(int(pid))
                    pickingObj.action_assign()
                    for packObj in pickingObj.move_ids:
                        prodId = packObj.product_id.id
                        if prodId in productList:
                            prodQty = float(prodData.get(str(prodId)))
                            packObj.write({'quantity': prodQty})
                            if prodQty < packObj.product_uom_qty:
                                backorder = True
                        else:
                            backorder = True
                    if instance_id:
                        sms_notify_enabled = self.env['connector.instance'].browse(
                            instance_id).sms_notify
                        if sms_notify_enabled:
                            sms = self.env['confirm.stock.sms'].create(
                                {'pick_ids': [(4, pickingObj.id)]})
                            sms.send_sms()
                    if backorder:
                        ctx['default_pick_ids'] = [(4, pickingObj.id)]
                        ctx['button_validate_picking_ids'] = pickingObj.ids
                        backOrderModel.with_context(ctx).process()
                    else:
                        pickingObj.with_context(
                            **{'skip_sms': True}).button_validate()
                    self.with_context(ctx).set_extra_values()
        except Exception as e:
            status = False
            status_message = "Error in Delivering Order: %s" % str(e)
            _logger.debug('## Exception set_order_partial_shipped(%s) : %s' % (
                orderId, status_message))
        finally:
            return {
                'status_message': status_message,
                'status': status
            }
