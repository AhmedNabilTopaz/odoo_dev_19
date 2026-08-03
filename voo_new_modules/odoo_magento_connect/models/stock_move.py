# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from urllib.parse import quote
from odoo import api, models, _


class StockMove(models.Model):
    _inherit = "stock.move"

    @api.model
    def magento2_stock_update(self, odoo_product_id, warehouseId):
        ctx = dict(self.env.context or {})
        bulk_stock_sync = ctx.get('bulk_stock_sync', False)
        mappingObj = self.env['connector.product.mapping'].search(
            [('name', '=', odoo_product_id)], limit=1)
        sku = mappingObj.name.default_code
        if mappingObj:
            instanceObj = mappingObj.instance_id
            mageProductId = mappingObj.ecomm_id
            stockItemId = mappingObj.magento_stock_id
            if mappingObj.instance_id.warehouse_id.id == warehouseId:
                ctx['warehouse'] = warehouseId
                productObj = self.env['product.product'].with_context(
                    ctx).browse(odoo_product_id)
                productQuantity = productObj.qty_available - \
                    productObj.outgoing_qty if instanceObj.connector_stock_action == 'qoh' else productObj.virtual_available
                if instanceObj.inventory_sync == 'enable' or bulk_stock_sync:
                    self.synch_magento2_quantity(
                        mageProductId, productQuantity, sku, stockItemId, instanceObj)
        return True

    @api.model
    def synch_magento2_quantity(self, mageProductId, productQuantity, sku, stockItemId, instanceObj):
        response = self.update_magento2_quantity(
            mageProductId, productQuantity, sku, stockItemId, instanceObj)
        if response[0] == 1:
            return True
        else:
            self.env['connector.sync.history'].create(
                {'status': 'no', 'action_on': 'product', 'action': 'c', 'error_message': response[1]})
            return False

    @api.model
    def update_magento2_quantity(self, mageProductId, productQuantity, sku, stockItemId, instanceObj):
        text = ''
        ctx = dict(self.env.context or {})
        ctx['instance_id'] = instanceObj.id
        try:
            sku = quote(sku, safe='')
        except Exception as e:
            sku = quote(sku.encode("utf-8"), safe='')
        if mageProductId:
            if not instanceObj.active:
                return [
                    0, ' Connection needs one Active Configuration setting.']
            else:
                try:
                    if type(productQuantity) == str:
                        productQuantity = productQuantity.split('.')[0]
                    if type(productQuantity) == float:
                        productQuantity = round(productQuantity)
                    productData = {"product": {
                        'id': mageProductId,
                        'extension_attributes': {'stock_item': {
                            'itemId': stockItemId,
                            'stock_id': 1,
                            'qty': productQuantity,
                            'is_in_stock': True if productQuantity > 0 else False
                        }}
                    }}

                    connection = self.env['connector.instance'].with_context(
                        ctx)._create_connection()
                    status = connection.get('status', False)
                    prodResponse = self.env['connector.snippet'].callMagentoApi(
                        baseUrl=connection.get('url', ''),
                        url='/V1/odoomagentoconnect/products',
                        method='post',
                        token=connection.get('token', ''),
                        data=productData
                    )
                    if not prodResponse:
                        return [0, ' Error in Updating Quantity for Magneto Product Id %s,Check synchronization history.' % (mageProductId)]
                    return [1, '']
                except Exception as e:
                    return [0, ' Error in Updating Quantity for Magneto Product Id %s, Reason >>%s' % (mageProductId, str(e))]
        else:
            return [0, 'Error in Updating Stock, Magento Product Id Not Found!!!']

    @api.model
    def update_magento2_stock(self, prodData, instance_obj):
        ctx = dict(self.env.context or {})
        ctx['instance_id'] = instance_obj.id
        productData = {}
        productData.update({"sourceItems":
                            prodData
                            })
        connection = self.env['connector.instance'].with_context(
            ctx)._create_connection()
        if connection:
            prodResponse = self.env['connector.snippet'].callMagentoApi(
                baseUrl=connection.get('url', ''),
                url='/V1/inventory/source-items',
                method='post',
                token=connection.get('token', ''),
                data=productData
            )
            if prodResponse == []:
                return True
            else:
                return False

    @api.model
    def magento2_update_bulk_stock(self, mapping_data, instance_obj):
        ctx = dict(self.env.context or {})
        productData = []
        warehouse_id = instance_obj.warehouse_id.id
        mob_stock_action = instance_obj.connector_stock_action
        odoo_ids = mapping_data.mapped('odoo_id')
        ctx['warehouse'] = warehouse_id
        prod_objs = self.env['product.product'].with_context(
            ctx).browse(odoo_ids)
        for prodobj in prod_objs:
            if warehouse_id:
                sku = prodobj.default_code
                productQuantity = prodobj.qty_available - \
                    prodobj.outgoing_qty if mob_stock_action == "qoh" else prodobj.virtual_available
                if type(productQuantity) == str:
                    productQuantity = productQuantity.split('.')[0]
                if type(productQuantity) == float:
                    productQuantity = round(productQuantity)
                Data = {
                    "sku": sku,
                    "source_code": "default",
                    'quantity': productQuantity,
                    'status': 1
                }
                productData.append(Data)
        message = self.env['stock.move'].update_magento2_stock(
            productData, instance_obj)
        if message:
            msg = [1, 'Stock for products successfully updated on Magento.']
        else:
            msg = [0, 'Stock for products not updated on Magento.']
        return msg
