# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, fields, models


class StockMove(models.Model):
    _inherit = "stock.picking"

    @api.model
    def magento2_sync_tracking_no(self, picking_obj, sale_order, track_vals):
        display_message = ''
        ctx = dict(self.env.context or {})

        order_id = sale_order.id
        ecomm_shipment = picking_obj.ecomm_shipment
        mapObj = self.env['connector.order.mapping'].search(
            [('odoo_order_id', '=', order_id)], limit=1)
        if mapObj:
            ecommerce_order_id = mapObj.ecommerce_order_id
            ctx['instance_id'] = mapObj.instance_id.id
            connection = self.env['connector.instance'].with_context(
                ctx)._create_connection()
            url = connection.get('url', '')
            token = connection.get('token', '')
            track_number = track_vals.get('track_number')
            title = track_vals.get('title')
            carrier_code = track_vals.get('carrier_code')
            shipTrack_vals = {
                "entity": {
                    "order_id": ecommerce_order_id,
                    "parent_id": ecomm_shipment,
                    "track_number": track_number,
                    "title": title,
                    "carrier_code": carrier_code
                }
            }
            shipTrackResponse = self.env['connector.snippet'].with_context(
                ctx).callMagentoApi(
                baseUrl=url,
                url='/V1/shipment/track',
                method='post',
                token=token,
                data=shipTrack_vals
            )
            if shipTrackResponse:
                display_message = 'Tracking number successfully added.'
            else:
                display_message = 'Error While Syncing Tracking Info At Magento.'
            return self.env['message.wizard'].genrated_message(display_message)
