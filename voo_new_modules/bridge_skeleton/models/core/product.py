# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

import binascii
import requests
from odoo import fields, api, models
from ..core.res_partner import _unescape
from odoo.fields import Domain
import logging
_logger = logging.getLogger(__name__)


class ProductProduct(models.Model):
    _inherit = 'product.product'

    connector_mapping_ids = fields.One2many(
        string='Ecomm Channel Mappings',
        comodel_name='connector.product.mapping',
        inverse_name='name',
        copy=False
    )
    connector_categ_ids = fields.One2many(
        string='Connector Extra Category',
        comodel_name='connector.extra.category',
        inverse_name='product_id',
        copy=False
    )

    @api.model
    def get_duplicity_avoid_domain(self, vals):
        domain = []
        if vals.get("default_code"):
            domain.append([("default_code", "=", vals.get('default_code'))])
        if vals.get("barcode"):
            domain.append([("barcode", "=", vals.get("barcode"))])
        return domain and Domain.OR(domain)

    @api.model
    def check_duplicity(self, vals):
        domain = self.get_duplicity_avoid_domain(vals)
        product_obj = False
        if domain:
            product_obj = self.search(domain, limit=1)
        return product_obj

    @api.model_create_multi
    def create(self, vals):
        final_data = []
        ecomm_ids = []
        new_quantities = []
        attr_value_ids = []
        prod_obj = self.env['product.product']
        ctx = dict(self.env.context or {})
        instance_id = ctx.get('instance_id')
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        product_obj = False
        new_quantity = False
        mapping_results = []
        if any(key in ctx for key in ecomm_channels):
            check_duplicate = self.env["connector.instance"].browse(
                instance_id).avoid_product_duplicity
            for val in vals:
                ecomm_id = int(val.pop('ecomm_id', 0))
                ecomm_ids.append(ecomm_id)
                new_quantity = int(val.pop('new_quantity', 0))
                new_quantities.append(new_quantity)
                attr_val_ids = val.get('value_ids', [])
                attr_value_ids.append(attr_val_ids)
                val = self.update_vals(val, instance_id, True)
                if check_duplicate:
                    product_obj = self.check_duplicity(val)
                    if product_obj:
                        prod_obj |= product_obj
                        mapping_results.append(
                            (product_obj, ecomm_id, new_quantity, attr_val_ids))
                        continue
                final_data.append(val)
                ecomm_ids.append(ecomm_id)
                new_quantities.append(new_quantity)
                attr_value_ids.append(attr_val_ids)
        else:
            final_data = vals
        if final_data:
            res = super(ProductProduct, self).create(final_data)
            prod_obj |= res
            mapping_results.extend(
                zip(res, ecomm_ids, new_quantities, attr_value_ids))
        for product_obj, ecomm_id, new_quantity, attr_val_ids in mapping_results:
            if product_obj and new_quantity:
                self.env['connector.snippet'].update_quantity({
                    'product_id': product_obj.id, 'new_quantity': new_quantity
                })
            if any(key in ctx for key in ecomm_channels):
                template_obj = product_obj.product_tmpl_id
                template_id = template_obj.id
                channel = "".join(list(set(ctx.keys()) & set(
                    ecomm_channels))) or 'Ecommerce' + str(instance_id)
                try:
                    if template_id:
                        extra_categ_objs = product_obj.connector_categ_ids.filtered(
                            lambda obj: obj.instance_id.id == instance_id)
                        if extra_categ_objs and not extra_categ_objs.product_tmpl_id:
                            extra_categ_objs.product_tmpl_id = template_id
                        domain = [('product_tmpl_id', '=', template_id)]
                        for attr_val_id in attr_val_ids:
                            attr_val_id = int(attr_val_id)
                            attr_id = self.env['product.attribute.value'].browse(
                                attr_val_id).attribute_id.id
                            search_domain = domain + \
                                [('attribute_id', '=', attr_id)]
                            attr_line_objs = self.env['product.template.attribute.line'].search(
                                search_domain)
                            for attr_line_obj in attr_line_objs:
                                attr_line_obj.value_ids = [(4, attr_val_id)]
                        if ecomm_id:
                            mapp_dict = {
                                'instance_id': instance_id,
                                'created_by': channel,
                                'ecomm_id': ecomm_id,
                            }
                            map_temp_objs = template_obj.connector_mapping_ids.filtered(
                                lambda obj: obj.instance_id.id == instance_id)
                            if not map_temp_objs:
                                map_temp_dict = mapp_dict.copy()
                                map_temp_dict.update({
                                    'name': template_id,
                                    'odoo_id': template_id,
                                })
                                self.env['connector.template.mapping'].create(
                                    map_temp_dict)
                            else:
                                map_temp_objs.need_sync = False
                            self.env['connector.snippet'].create_odoo_connector_mapping(
                                'connector.product.mapping', ecomm_id, product_obj.id,
                                instance_id, channel=channel
                            )
                except Exception as e:
                    _logger.warning("Product create exception : %r", e)
        return prod_obj

    def write(self, vals):
        ctx = dict(self.env.context or {})
        instance_id = ctx.get('instance_id', False)
        if any(key in ctx for key in dict(self.env['connector.snippet']._get_ecomm_extensions()).keys()):
            vals.pop('ecomm_id', None)
            vals = self.update_vals(vals, instance_id)
        for prod_obj in self:
            for mapped_obj in prod_obj.connector_mapping_ids:
                mapped_obj.need_sync = False if instance_id and mapped_obj.instance_id.id == instance_id else True
            for temp_map_obj in prod_obj.product_tmpl_id.connector_mapping_ids:
                temp_map_obj.need_sync = False if instance_id and temp_map_obj.instance_id.id == instance_id else True
        return super(ProductProduct, self).write(vals)

    def update_vals(self, vals, instance_id, create=False):
        if vals.get('default_code'):
            vals['default_code'] = _unescape(vals['default_code'])
        route = vals.pop('route', False)
        if route:
            vals['route_ids'] = [(6, 0, route)]
        if 'name' in vals:
            vals['name'] = _unescape(vals.get('name', ''))
        if 'description' in vals:
            vals['description'] = _unescape(vals.get('description', ''))
        if 'description_sale' in vals:
            vals['description_sale'] = _unescape(
                vals.get('description_sale', ''))
        category_ids = vals.pop('category_ids', None)
        if category_ids:
            categ_ids = list(set(category_ids))
            default_categ_obj = self.env["connector.instance"].browse(
                instance_id).category
            if default_categ_obj and create:
                vals['categ_id'] = default_categ_obj.id
            if create:
                extra_categ_objs = self.env['connector.extra.category'].create({
                    'instance_id': instance_id, 'categ_ids': [(6, 0, categ_ids)]
                })
                vals['connector_categ_ids'] = [(6, 0, [extra_categ_objs.id])]
            else:
                extra_categ_objs = self.connector_categ_ids.filtered(
                    lambda obj: obj.instance_id.id == instance_id)
                if extra_categ_objs:
                    extra_categ_objs.write({'categ_ids': [(6, 0, categ_ids)]})
                else:
                    extra_categ_objs = self.env['connector.extra.category'].create({
                        'instance_id': instance_id, 'categ_ids': [(6, 0, categ_ids)]
                    })
                    vals['connector_categ_ids'] = [
                        (6, 0, [extra_categ_objs.id])]
        attr_val_ids = vals.pop('value_ids', [])
        product_template_attribute_value_ids = []
        product_tmpl_id = vals.get('product_tmpl_id', 0)
        for attr_val_id in attr_val_ids:
            obj = self.env['product.template.attribute.value'].search(
                [('product_tmpl_id', '=', product_tmpl_id), ('product_attribute_value_id', '=', attr_val_id)], limit=1)
            if obj:
                product_template_attribute_value_ids.append(obj.id)
        if product_template_attribute_value_ids:
            vals['product_template_attribute_value_ids'] = [
                (6, 0, product_template_attribute_value_ids)]
        image_url = vals.pop('image_url', False)
        if image_url:
            vals['image_1920'] = binascii.b2a_base64(
                requests.get(image_url, verify=False).content)
        return vals

    def unlink(self):
        instance_ids = self.env['connector.instance'].search([('active', '=', True), ('delete_mappings', '=', True)])
        mappings_data = {}
        if instance_ids:
            mappings = self.env['connector.product.mapping'].search([('name', 'in', self.ids)])
            for instance in instance_ids:
                mappings_data[instance.id] = (mappings.filtered(lambda m: m.instance_id == instance).mapped('ecomm_id'), None)

        resp = super(ProductProduct, self).unlink()
        if resp and mappings_data:
            self.env['connector.snippet'].delete_connector_mapping('Product', mappings_data)
        return resp