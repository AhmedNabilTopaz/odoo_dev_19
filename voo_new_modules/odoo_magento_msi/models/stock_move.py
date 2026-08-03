# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models


class StockMove(models.Model):
    _inherit = "stock.move"

    @api.model_create_multi
    def create(self, vals_list):
        ctx = dict(self.env.context or {})
        if 'magento2' in ctx:
            location_id = ctx.get('odoo_location_id',0)
            for vals in vals_list:
                if location_id and vals:
                    vals['location_id'] = int(location_id)
        return super(StockMove, self).create(vals_list)

    @api.model
    def check_warehouse_location(self, location_obj, company_id):
        warehouse_model = self.env['stock.warehouse']
        locationObj = location_obj
        while location_obj:
            warehouse_obj = warehouse_model.search([
                ('lot_stock_id', '=', location_obj.id),
                ('company_id', '=', company_id)
            ], limit=1)
            if warehouse_obj:
                return warehouse_obj.id
            location_obj = location_obj.location_id
        return locationObj.warehouse_id.id

    @api.model
    def magento2_stock_update(self, odoo_product_id, warehouseId):
        ctx = dict(self.env.context or {})
        url = ''
        mappingObj = self.env['connector.product.mapping'].search(
            [('name', '=', odoo_product_id)], limit=1)
        sku = mappingObj.name.default_code
        if mappingObj:
            instanceObj = mappingObj.instance_id
            mageProductId = mappingObj.ecomm_id
            ctx['instance_id'] = instanceObj.id
            warehouseMaps = self.env['magento.source'].search(
                [('instance_id', '=', instanceObj.id), ('warehouse_id', '=', warehouseId)])
            if instanceObj.inventory_sync == 'enable' and warehouseMaps:
                locationSourceId = self.location_id.id
                locationDestId = self.location_dest_id.id
                sourceLocation = warehouseMaps.filtered(
                    lambda x: x.location_id.id == locationSourceId)
                destLocation = warehouseMaps.filtered(
                    lambda x: x.location_id.id == locationDestId)
                if sourceLocation and destLocation:
                    data = {
                        'originSourceCode': sourceLocation.mage_source_code,
                        'destinationSourceCode': destLocation.mage_source_code,
                        'items': [{'sku': sku, 'qty': self.product_uom_qty}]
                    }
                    url = '/V1/inventory/bulk-partial-source-transfer'
                elif sourceLocation or destLocation:
                    location = destLocation or sourceLocation
                    ctx['location'] = location.location_id.id
                    productObj = self.env['product.product'].with_context(
                        ctx).browse(odoo_product_id)
                    productQuantity = productObj.qty_available - \
                        productObj.outgoing_qty if instanceObj.connector_stock_action == 'qoh' else productObj.virtual_available
                    data = {'sourceItems': [
                        {'sku': sku, 'source_code': location.mage_source_code,
                            'quantity': productQuantity, 'status': 1}
                    ]}
                    url = '/V1/odoomagentoconnect/inventory/source-items'
                if url:
                    connection = self.env['connector.instance'].with_context(
                        ctx)._create_connection()
                    resp = self.env['connector.snippet'].with_context(ctx).callMagentoApi(
                        baseUrl=connection.get('url', ''),
                        url=url,
                        method='post',
                        token=connection.get('token', ''),
                        data=data
                    )
                    # if not resp:
                    #     msg = f'Error in Updating Quantity for Magneto Product Id - {mageProductId}, Check synchronization history.'
                    #     self.env['connector.sync.history'].create(
                    #         {'status': 'no', 'action_on': 'product', 'instance_id': instanceObj.id, 'action': 'c', 'error_message': msg})
                    #     return False
        return True

    @api.model
    def magento2_update_bulk_stock(self, mapping_data, instance_obj):
        ctx = dict(self.env.context or {})
        productData = []
        warehouse_id = instance_obj.warehouse_id.id
        mob_stock_action = instance_obj.connector_stock_action
        odoo_ids = mapping_data.mapped('odoo_id')
        sourceMaps = self.env['magento.source'].search(
            [('instance_id', '=', instance_obj.id), ('warehouse_id', '=', warehouse_id)])
        for sourceMap in sourceMaps:
            ctx['location'] = sourceMap.location_id.id
            for odoo_id in odoo_ids:
                prodobj = self.env['product.product'].with_context(
                    ctx).browse(odoo_id)
                if warehouse_id and prodobj:
                    sku = prodobj.default_code
                    productQuantity = prodobj.qty_available - \
                        prodobj.outgoing_qty if mob_stock_action == "qoh" else prodobj.virtual_available
                    if type(productQuantity) == str:
                        productQuantity = productQuantity.split('.')[0]
                    if type(productQuantity) == float:
                        productQuantity = round(productQuantity)
                    Data = {
                        "sku": sku,
                        "source_code": sourceMap.mage_source_code,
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

    def fetch_stock_warehouse(self):
        ctx = dict(self.env.context or {})
        if 'stock_from' not in ctx:
            ecomm_channels = dict(self.env['connector.snippet']._get_ecomm_extensions()).keys()

            warehouseMaps = self.env['magento.source'].search([('instance_id.ecomm_type', '=', 'magento2')])
            instance_obj = self.env['connector.instance'].search([('active','=',True),('ecomm_type','=','magento2')], limit=1)

            stock_data = []
            for data in self:
                odoo_product_id = data.product_id.id
                flag = True
                if data.origin:
                    sale_objs = data.env['sale.order'].search(
                        [('name', '=', data.origin)])
                    if sale_objs:
                        order_channel = sale_objs[0].ecommerce_channel
                        if order_channel in ecomm_channels and data.picking_id \
                                and data.picking_id.picking_type_code == 'outgoing':
                            flag = False
                if flag:
                    locations = warehouseMaps.filtered(lambda x: x.location_id.id in data.location_id.ids + data.location_dest_id.ids)
                    stock_data.extend(data.get_stock_sync_data(odoo_product_id, locations))

            if stock_data and instance_obj:
                ctx['instance_id'] = instance_obj.id
                api_data = {'sourceItems': stock_data }
                url = '/V1/odoomagentoconnect/inventory/source-items'
                connection = self.env['connector.instance'].with_context(ctx)._create_connection()
                resp = self.env['connector.snippet'].with_context(ctx).callMagentoApi(
                        baseUrl=connection.get('url', ''),
                        url=url,
                        method='post',
                        token=connection.get('token', ''),
                        data=api_data
                    )
        return True

    def get_stock_sync_data(self, product_id, locations):
        mappingObj = self.env['connector.product.mapping'].search(
            [('name', '=', product_id)], limit=1)
        sku = mappingObj.name.default_code
        items = []
        if mappingObj and sku:
            instanceObj = mappingObj.instance_id
            if instanceObj.inventory_sync == 'enable':
                for loc_map in locations:
                    productObj = self.env['product.product'].with_context(
                        location = loc_map.location_id.id).browse(product_id)
                    productQuantity = productObj.qty_available - productObj.outgoing_qty if instanceObj.connector_stock_action == 'qoh' else productObj.virtual_available
                    items.append(
                        {'sku': sku, 'source_code': loc_map.mage_source_code, 'quantity': productQuantity, 'status': 1})
        return items
