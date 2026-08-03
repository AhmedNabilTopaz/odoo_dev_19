# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

import json
import re
import requests
from odoo import api, models
from odoo.http import request
import logging
_logger = logging.getLogger(__name__)


class ConnectorSnippet(models.TransientModel):
    _inherit = "connector.snippet"

    @api.model
    def _get_ecomm_extensions(self):
        res = super(ConnectorSnippet, self)._get_ecomm_extensions().__add__(
            [('magento2', 'Magento 2')])
        return res

    @api.model
    def callMagentoApi(self, url, method, token='', data={}, params=[], base_url='', **kwargs):
        _logger.debug("Call %r : %r ", method.upper(), url)
        action = 'a'
        connection_model = self.env['connector.instance']
        if not token:
            connection = connection_model._create_connection()
            if connection:
                base_url = connection.get('url')
                token = connection.get('token')
        instance_id = self.env.context.get('instance_id')
        if not base_url:
            if instance_id:
                connection_obj = connection_model.browse(instance_id)
            else:
                connection_obj = connection_model.search(
                    [('active', '=', True)], limit=1)
            base_url = connection_obj.name

        api_url = base_url + "/index.php/rest" + url
        token = token.replace('"', "")
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        try:
            user_agent = request.httprequest.environ.get('HTTP_USER_AGENT', '')
            headers.update({'User-Agent': user_agent})
        except Exception as e:
            _logger.debug("USER_AGENT Error: %r", e)

        if data:
            tmp = json.dumps(data, indent=4)
            _logger.debug("Request Data: "+tmp)
        if method == 'get':
            response = requests.get(
                api_url, headers=headers, verify=False, params=params)
        elif method == 'post':
            action = 'b'
            payload = json.dumps(data)
            response = requests.post(
                api_url, headers=headers, data=payload, verify=False, params=params)
        elif method == 'put':
            action = 'c'
            payload = json.dumps(data)
            response = requests.put(
                api_url, headers=headers, data=payload, verify=False, params=params)
        elif method == 'delete':
            response = requests.delete(
                api_url, headers=headers, verify=False, params=params)
        else:
            return "Wrong API method is selected."
        try:
            response_data = json.loads(response.text)
        except Exception as e:
            response_data = {
                'message': str(e),
                'parameters': {'reason': response.reason, 'text': response.text}
            }
        tmp = json.dumps(response_data, indent=4)
        _logger.debug("Response: "+tmp)
        if not response.ok:
            self.env['connector.sync.history'].create({
                'status': 'no',
                'instance_id': instance_id,
                'action_on': 'api',
                'action': action,
                'error_message': "Error in calling api " + url + " :\n"+response_data.get('message', '') +
                "\n"+str(response_data.get('parameters', ''))
            })
            return {}
        return response_data

    @api.model
    def sync_attribute_set(self, data):
        ctx = dict(self.env.context or {})
        res = False
        attr_set_env = self.env['magento.attribute.set']
        set_name = data.get('name')
        set_id = data.get('set_id', 0)
        if set_name and set_id:
            instance_id = ctx.get('instance_id', False)
            set_map_obj = attr_set_env.search([
                ('set_id', '=', set_id),
                ('instance_id', '=', instance_id)
            ], limit=1)
            if not set_map_obj:
                set_map_obj = attr_set_env.create({
                    'name': set_name,
                    'set_id': set_id,
                    'created_by': 'Magento',
                    'instance_id': instance_id
                })
            if set_map_obj:
                update_dict = {
                    'name': set_name
                }
                attribute_ids = data.get('attribute_ids', [])
                if attribute_ids:
                    update_dict['attribute_ids'] = [
                        (6, 0, attribute_ids)]
                else:
                    update_dict['attribute_ids'] = [[5]]
                res = set_map_obj.write(update_dict)
        return res

    def create_magento2_connector_mapping(self, model, data, connection):
        if connection.get('status', False):
            ecomm_id, odoo_id, name = data.get('ecomm_id', 0), data.get(
                'odoo_id', 0), data.get('name', 0)
            if model == 'connector.attribute.mapping':
                data = {'attribute': {
                    'name': name,
                    'magento_id': ecomm_id,
                    'odoo_id': odoo_id,
                    'created_by': 'Odoo'
                }}
                self.callMagentoApi(
                    baseUrl=connection.get('url'),
                    url='/V1/odoomagentoconnect/attribute',
                    method='post',
                    token=connection.get('token'),
                    data=data
                )
            elif model == 'connector.category.mapping':
                data = {'category': {
                    'magento_id': ecomm_id,
                    'odoo_id': odoo_id,
                    'created_by': 'Odoo'
                }}
                self.callMagentoApi(
                    baseUrl=connection.get('url'),
                    url='/V1/odoomagentoconnect/category',
                    method='post',
                    token=connection.get('token'),
                    data=data
                )
        return True

    def update_magento2_connector_mapping(self, model, data, connection):
        if connection.get('status', False):
            ecomm_id, odoo_id, name = data.get('ecomm_id', 0), data.get(
                'odoo_id', 0), data.get('name', 0)
            if model == 'connector.category.mapping':
                self.callMagentoApi(
                    baseUrl=connection.get('url'),
                    url='/V1/odoomagentoconnect/category',
                    method='put',
                    token=connection.get('token'),
                    data={'categoryId': ecomm_id, 'name': name}
                )
        return True

    def manual_connector_order_operation(self, opr, ecomm, sale_order, opr_obj=False):
        if opr == 'shipment':
            itemData = {}
            for moveLine in opr_obj.move_line_ids:
                productSku = moveLine.product_id.default_code or False
                if productSku:
                    quantity = moveLine.quantity
                    itemData[productSku] = int(quantity)
            self = self.with_context(itemData=itemData)

        if opr == 'invoice':
            itemData = {}
            instance_id = self.env['connector.instance'].search(
                [('ecomm_type', '=', 'magento2')], limit=1)
            for moveLine in opr_obj.invoice_line_ids:
                productId = moveLine.product_id.id
                productMap = self.env['connector.product.mapping'].search(
                    [('odoo_id', '=', productId), ('instance_id.ecomm_type', '=', 'magento2')], limit=1)
                if productMap:
                    instance_id = productMap.instance_id
                    quantity = moveLine.quantity
                    itemData[productMap.ecomm_id] = int(quantity)
                else:
                    carrier_obj = sale_order.carrier_id
                    odoo_product_id = carrier_obj.product_id.id
                    if productId == odoo_product_id:
                        itemData['shipping'] = moveLine.price_subtotal
                    else:
                        if instance_id:
                            connection_obj = self.env['connector.instance'].browse(
                                instance_id.id)
                            odoo_product_obj = connection_obj.connector_discount_product.id
                            if productId == odoo_product_obj:
                                itemData['discount'] = moveLine.price_subtotal
            self = self.with_context(itemData=itemData)

        return super(ConnectorSnippet, self).manual_connector_order_operation(
            opr, ecomm, sale_order, opr_obj
        )

    def delete_magento2_mappings(self, magento_ids, mage_model, connection, odoo_ids=[]):
        data = {
            'data': {
                'magento_ids': magento_ids,
                'model': mage_model,
                'odoo_ids': odoo_ids
            }
        }
        resp = self.callMagentoApi(
            baseUrl=connection.get('url', ''),
            url='/V1/odoomagentoconnect/deletemappings',
            method='post',
            token=connection.get('token', ''),
            data=data
        )
        return True

    def sync_order_status(self):
        success, failure, notinvoiceorship, alreadysynced, message = [], [], [], [], ''
        ctx = dict(self.env.context or {})
        instance_id, channel, operation = ctx.get('instance_id', False), ctx.get(
            'ecomm_channel', ''), ctx.get('operation', '')
        map_objs = self.env[ctx.get('active_model')].browse(
            ctx.get('active_ids', []))
        if instance_id:
            connection = self.env['connector.instance'].with_context(
                ctx)._create_connection()
            if operation == 'invoice':
                for map_obj in map_objs:
                    order_obj = map_obj.odoo_order_id
                    increment_id, invoice_objs = map_obj.name, order_obj.invoice_ids.filtered(
                        lambda x: x.move_type == 'out_invoice')
                    for obj in invoice_objs:
                        if obj.payment_state in ['paid', 'in_payment']:
                            ecomm_invoice = obj.ecomm_invoice
                            if not ecomm_invoice:
                                itemData = {}
                                for moveLine in obj.invoice_line_ids:
                                    productId = moveLine.product_id.id
                                    productMap = self.env['connector.product.mapping'].search(
                                        [('odoo_id', '=', productId), ('instance_id', '=', instance_id)], limit=1)
                                    if productMap:
                                        quantity = moveLine.quantity
                                        itemData[productMap.ecomm_id] = int(
                                            quantity)
                                    else:
                                        carrier_obj = order_obj.carrier_id
                                        odoo_product_id = carrier_obj.product_id.id
                                        if productId == odoo_product_id:
                                            itemData['shipping'] = moveLine.price_subtotal
                                        else:
                                            connection_obj = self.env['connector.instance'].browse(
                                                instance_id)
                                            odoo_product_obj = connection_obj.connector_discount_product.id
                                            if productId == odoo_product_obj:
                                                itemData['discount'] = moveLine.price_subtotal
                                ctx['itemData'] = itemData
                                success, failure = self.with_context(ctx).response_of_sync_order_station(
                                    channel, connection, 'invoice', 'OrderInvoice', increment_id, obj, order_obj, success, failure, instance_id)
                            else:
                                if order_obj.name not in alreadysynced:
                                    alreadysynced.append(obj.name)
                        else:
                            if order_obj.name not in notinvoiceorship:
                                notinvoiceorship.append(obj.name)

                channel2 = channel.capitalize()
                opr2 = operation.capitalize()
                if success:
                    message += '{} Id  {} , has been created at {},\n'.format(
                        opr2, success, channel2)
                if failure:
                    message += '{} Id  {}  has not created at {},\n'.format(
                        opr2, failure, channel2)
                if alreadysynced:
                    message += '{} Id  {}  already synced at {},\n'.format(
                        opr2, alreadysynced, channel2)
                if notinvoiceorship:
                    message += '{} Id  {}  not created at odoo yet\n'.format(
                        opr2, notinvoiceorship)
                return self.env['message.wizard'].genrated_message(message)
            else:
                return super(ConnectorSnippet, self).sync_order_status()
