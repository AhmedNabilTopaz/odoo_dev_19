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


class ProductTemplate(models.Model):
    _inherit = "product.template"

    config_sku = fields.Char(string='SKU')
    config_barcode = fields.Char(string="BARCODE")
    connector_mapping_ids = fields.One2many(
        string='Ecomm Channel Mappings',
        comodel_name='connector.template.mapping',
        inverse_name='name',
        copy=False
    )
    connector_categ_ids = fields.One2many(
        string='Connector Extra Category',
        comodel_name='connector.extra.category',
        inverse_name='product_tmpl_id',
        copy=False
    )

    @api.model
    def get_duplicity_avoid_domain(self, vals):
        domain = []
        if vals.get("config_sku"):
            domain.append([("config_sku", "=", vals.get('config_sku'))])
        if vals.get("config_barcode"):
            domain.append(
                [("config_barcode", "=", vals.get("config_barcode"))])
        return domain and Domain.OR(domain)

    @api.model
    def check_duplicity(self, vals):
        domain = self.get_duplicity_avoid_domain(vals)
        template_obj = False
        if domain:
            template_obj = self.search(domain, limit=1)
        return template_obj

    @api.model_create_multi
    def create(self, vals):
        final_data = []
        ecomm_ids = []
        mapping_results = []
        prod_obj = self.env['product.template']
        ctx = dict(self.env.context or {})
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        instance_id = ctx.get('instance_id')
        response = False
        if any(key in ctx for key in ecomm_channels):
            check_duplicate = self.env["connector.instance"].browse(
                instance_id).avoid_product_duplicity
            for val in vals:
                ecomm_id = val.pop('ecomm_id', 0)
                ecomm_ids.append(ecomm_id)
                val.pop('new_quantity', 0)
                val = self.update_vals(val, instance_id, True)
                if check_duplicate:
                    response = self.check_duplicity(val)
                    if response:
                        prod_obj |= response
                        mapping_results.append((response, ecomm_id))
                        continue
                final_data.append(val)
                ecomm_ids.append(ecomm_id)
        else:
            final_data = vals

        if final_data:
            res = super(ProductTemplate, self).create(final_data)
            prod_obj |= res
            mapping_results.extend(zip(res, ecomm_ids))

        if any(key in ctx for key in ecomm_channels) and 'configurable' in ctx:
            channel = "".join(list(set(ctx.keys()) & set(
                ecomm_channels))) or 'Ecommerce' + str(instance_id)
            for response, ecomm_id in mapping_results:
                self.env['connector.snippet'].create_odoo_connector_mapping(
                    'connector.template.mapping', ecomm_id, response.id, instance_id, is_variants=True, created_by=channel)
        return prod_obj

    def write(self, vals):
        ctx = dict(self.env.context or {})
        instance_id = ctx.get('instance_id')
        ecomm_cannels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        if any(key in ctx for key in ecomm_cannels):
            vals.pop('ecomm_id', 0)
            vals = self.update_vals(vals, instance_id)
        for tempObj in self:
            for tempMapObj in tempObj.connector_mapping_ids:
                tempMapObj.need_sync = False if instance_id and tempMapObj.instance_id.id == instance_id else True
        return super(ProductTemplate, self).write(vals)

    def unlink(self):
        instance_ids = self.env['connector.instance'].search([('active', '=', True), ('delete_mappings', '=', True)])
        mappings_data, vrntMappings_data = {}, {}
        if instance_ids:
            mappings = self.env['connector.template.mapping'].search([('is_variants', '=', True), ('name', 'in', self.ids)])
            variants = self.mapped('product_variant_ids')
            vrntMappings = self.env['connector.product.mapping'].search([('name', 'in', variants.ids)])
            for instance in instance_ids:
                mappings_data[instance.id] = (mappings.filtered(lambda m: m.instance_id == instance).mapped('ecomm_id'), None)
                vrntMappings_data[instance.id] = (vrntMappings.filtered(lambda m: m.instance_id == instance).mapped('ecomm_id'), None)

        resp = super(ProductTemplate, self).unlink()
        if resp:
            if mappings_data:
                self.env['connector.snippet'].delete_connector_mapping('Template', mappings_data)
            if vrntMappings_data:
                self.env['connector.snippet'].delete_connector_mapping('Product', vrntMappings_data)
        return resp

    def _create_variant_ids(self):
        ctx = dict(self.env.context or {})
        ecomm_cannels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        if any(key in ctx for key in ecomm_cannels):
            return True
        else:
            return super(ProductTemplate, self)._create_variant_ids()

    def update_vals(self, vals, instance_id, create=False):
        if vals.get('default_code'):
            vals['config_sku'] = _unescape(vals.pop('default_code', ''))
        if vals.get('barcode'):
            vals['config_barcode'] = vals.pop('barcode', False)
        route = vals.pop('route', False)
        if route:
            vals['route_ids'] = [(6, 0, route)]
        if 'name' in vals:
            vals['name'] = _unescape(vals['name'])
        if 'description' in vals:
            vals['description'] = _unescape(vals['description'])
        if 'description_sale' in vals:
            vals['description_sale'] = _unescape(vals['description_sale'])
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
        image_url = vals.pop('image_url', False)
        if image_url:
            vals['image_1920'] = binascii.b2a_base64(
                requests.get(image_url, verify=False).content)
        vals.pop('attribute_list', None)
        return vals
