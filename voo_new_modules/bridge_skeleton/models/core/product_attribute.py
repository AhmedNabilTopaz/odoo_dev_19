# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models


class ProductAttribute(models.Model):
    _inherit = 'product.attribute'

    @api.model
    def get_duplicity_avoid_domain(self, vals):
        domain = []
        if vals.get("name"):
            domain += [("name", "=ilike", vals.get('name'))]
        return domain

    @api.model
    def check_duplicity(self, vals):
        domain = self.get_duplicity_avoid_domain(vals)
        return self.search(domain, limit=1) if domain else self.env['product.attribute']

    @api.model_create_multi
    def create(self, vals):
        attr_obj = self.env['product.attribute']
        final_data = []
        ctx = dict(self.env.context or {})
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        attribute_obj = False
        if any(key in ctx for key in ecomm_channels):
            instance_id = ctx.get('instance_id')
            for val in vals:
                if self.env["connector.instance"].browse(instance_id).avoid_attribute_duplicity:
                    attribute_obj = self.check_duplicity(val)
                    if attribute_obj:
                        attr_obj |= attribute_obj
                        continue
                final_data.append(val)
        else:
            final_data = vals
        res = super(ProductAttribute, self).create(final_data)
        attr_obj |= res
        return attr_obj

    def unlink(self):
        instance_ids = self.env['connector.instance'].search([('active', '=', True), ('delete_mappings', '=', True)])
        mappings_data = {}
        if instance_ids:
            mappings = self.env['connector.attribute.mapping'].search([('name', 'in', self.ids)])
            for instance in instance_ids:
                mappings_data[instance.id] = (mappings.filtered(lambda m: m.instance_id == instance).mapped('ecomm_id'), None)

        resp = super(ProductAttribute, self).unlink()
        if resp and mappings_data:
            self.env['connector.snippet'].delete_connector_mapping('Attribute', mappings_data)
        return resp


class ProductAttributeValue(models.Model):
    _inherit = 'product.attribute.value'

    @api.model
    def get_duplicity_avoid_domain(self, vals):
        domain = []
        if vals.get("name"):
            domain += [("name", "=ilike", vals.get('name'))]
            domain = ["&"] + domain + \
                [("attribute_id", "=", vals.get("attribute_id", False))]
        return domain

    @api.model
    def check_duplicity(self, vals):
        domain = self.get_duplicity_avoid_domain(vals)
        return self.search(domain, limit=1) if domain else self.env['product.attribute.value']

    @api.model_create_multi
    def create(self, vals):
        attr_val_obj = self.env['product.attribute.value']
        final_data = []
        ctx = dict(self.env.context or {})
        value_obj = False
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        if any(key in ctx for key in ecomm_channels):
            instance_id = ctx.get('instance_id')
            for val in vals:
                if self.env["connector.instance"].browse(instance_id).avoid_attribute_duplicity:
                    value_obj = self.check_duplicity(val)
                    if value_obj:
                        attr_val_obj |= value_obj
                        continue
                final_data.append(val)
        else:
            final_data = vals
        res = super(ProductAttributeValue, self).create(final_data)
        attr_val_obj |= res
        return attr_val_obj

    def unlink(self):
        instance_ids = self.env['connector.instance'].search([('active', '=', True), ('delete_mappings', '=', True)])
        mappings_data = {}
        if instance_ids:
            mappings = self.env['connector.option.mapping'].search([('name', 'in', self.ids)])
            for instance in instance_ids:
                mappings_data[instance.id] = (mappings.filtered(lambda m: m.instance_id == instance).mapped('ecomm_id'), None)

        resp = super(ProductAttributeValue, self).unlink()
        if resp and mappings_data:
            self.env['connector.snippet'].delete_connector_mapping('Option', mappings_data)
        return resp
