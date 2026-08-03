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

    def _get_magento2_product_qty(self, prod_obj, instance_id, stock_item_id=False, stock_id=1):
        return {}

    def _export_magento2_specific_product(self, vrnt_obj, template_sku, instance_id, channel, url, token, connection):
        res = super(ConnectorSnippet, self)._export_magento2_specific_product(
            vrnt_obj, template_sku, instance_id, channel, url, token, connection)
        if res and res.get('id'):
            self._sync_magento2_product_stock(vrnt_obj.id, res.get(
                'id'), res.get('sku'), instance_id, connection)
        return res

    def _update_magento2_specific_product(self, prod_map_obj, url, token, channel, connection):
        res = super(ConnectorSnippet, self)._update_magento2_specific_product(
            prod_map_obj, url, token, channel, connection)
        if res and res[1]:
            self._sync_magento2_product_stock(
                res[1], prod_map_obj.ecomm_id, prod_map_obj.name.default_code, connection.get('instance_id'), connection)
        return res

    def _sync_magento2_product_stock(self, product_id, ecomm_id, sku, instance_id, connection):
        instanceObj = self.env['connector.instance'].browse(instance_id)
        if instanceObj.inventory_sync == 'enable':
            ctx = dict(self.env.context or {})
            ctx['instance_id'] = instance_id
            sourceItems = []
            sourceMaps = self.env['magento.source'].search(
                [('instance_id', '=', instance_id)])

            for sourceMap in sourceMaps:
                ctx['location'] = sourceMap.location_id.id

                productObj = self.env['product.product'].with_context(
                    ctx).browse(product_id)
                productQuantity = productObj.qty_available - \
                    productObj.outgoing_qty if instanceObj.connector_stock_action == 'qoh' else productObj.virtual_available

                sourceItems.append(
                    {'sku': sku, 'source_code': sourceMap.mage_source_code, 'quantity': productQuantity, 'status': 1})
            if sourceItems:
                data = {'sourceItems': sourceItems}
                resp = self.env['connector.snippet'].with_context(ctx).callMagentoApi(
                    baseUrl=connection.get('url', ''),
                    url='/V1/inventory/source-items',
                    method='post',
                    token=connection.get('token', ''),
                    data=data
                )
                if not resp:
                    msg = f'Error in Updating Quantity for Magneto Product Id - {ecomm_id}, Check synchronization history.'
                    self.env['connector.sync.history'].create(
                        {'status': 'no', 'action_on': 'product', 'instance_id': instance_id, 'action': 'c', 'error_message': msg})
                    return False
        return True
