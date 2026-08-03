# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models

class ConnectorSnippet(models.TransientModel):
    _inherit = "connector.snippet"

    def magento2_order_status_sync_operation(self, connection, opr, api_opr, increment_id):
        if opr == 'shipment':
            text, status, ecomm_order_status_response = '', 'no', ''
            if connection.get('status', ''):
                order_data = {'orderId': increment_id}
                ctx = dict(self.env.context or {})
                instance_id = connection.get('instance_id')
                item_data = ctx.get('itemData')
                if item_data:
                    tracking_data = ctx.get('tracking_data')
                    if tracking_data:
                        item_data['tracking_data'] = tracking_data
                    source = {}
                    data = self.env['connector.order.mapping'].search(
                        [('name', '=', increment_id)])
                    pickObj = data.odoo_order_id.picking_ids.filtered(
                        lambda p: p.state == "done")
                    if ctx.get('button_validate_picking_ids'):
                        pickObj = self.env['stock.picking'].browse(
                            ctx.get('button_validate_picking_ids'))
                    for pack in pickObj.move_line_ids:
                        location = self.env['magento.source'].search(
                            [('location_id', '=', pack.location_id.id), ('instance_id', '=', instance_id)], limit=1).mage_source_code or 'default'
                        sku = pack.product_id.default_code
                        item_data.pop(sku, False)
                        if location in source.keys():
                            source[location][sku] = pack.quantity
                        else:
                            source[location] = {sku: pack.quantity}
                    if source:
                        item_data['sources'] = source
                    order_data.update(itemData=item_data)
                api_response = self.with_context(ctx).callMagentoApi(
                    baseUrl=connection.get('url', ''),
                    url='/V1/odoomagentomsi/' + api_opr,
                    method='post',
                    token=connection.get('token', ''),
                    data=order_data
                )

                if api_response:
                    text = '%s of order %s has been successfully updated on magento.' % (
                        opr, increment_id)
                    status = 'yes'
                    ecomm_order_status_response = api_response
                else:
                    text = 'Magento %s Error For Order %s , Error' % (
                        opr, increment_id)
            else:
                text = 'Magento %s Error For Order %s >> Could not able to connect Magento.' % (
                    opr, increment_id)
            return {
                'text': text,
                'status': status,
                'ecomm_order_status_response': ecomm_order_status_response
            }
        else:
            return super(ConnectorSnippet, self).magento2_order_status_sync_operation(connection, opr, api_opr, increment_id)

    @api.model
    def update_quantity_per_source(self, product, data):
        ctx = dict(self.env.context)
        ctx['stock_from'] = 'magento2'
        for source in data:
            mapping = self.env['magento.source'].search(
                [('instance_id', '=', ctx.get('instance_id')), ('mage_source_code', '=', source)], limit=1)

            if mapping:
                quant = self.env['stock.quant'].with_context(ctx).create({
                    'product_id': product.id,
                    'location_id': mapping.location_id.id,
                    'inventory_quantity': int(data.get(source, 0))
                })

                quant.with_context(ctx).action_apply_inventory()
        return True
