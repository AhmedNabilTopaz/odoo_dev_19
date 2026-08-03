# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import fields, models, api

class MagentoSource(models.Model):
    _name = "magento.source"
    _description = "Magento Source Mappings"
    _rec_name = "mage_source_code"

    instance_id = fields.Many2one(
        'connector.instance', string='Connector Instance')
    warehouse_id = fields.Many2one('stock.warehouse', string='Warehouse')
    location_id = fields.Many2one(
        'stock.location', string='Warehouse Location')
    mage_source_code = fields.Char(string='Magento Source Code')

    _sql_constraints = [('unique_source_location_map', 'unique (instance_id, mage_source_code, location_id)',
                         'Source and Location mapping must be unique per instance')]

    @api.model_create_multi
    def create(self, vals):
        resp = False
        for val in vals:
            val = self.update_vals(val)
            resp = self.check_mapping(val)
        if resp:
            return resp
        else:
            res = super(MagentoSource, self).create(vals)
            return res

    def write(self, vals):
        vals = self.update_vals(vals)
        return super(MagentoSource, self).write(vals)

    def update_vals(self, vals):
        ctx = dict(self.env.context or {})
        if ctx.get('instance_id'):
            vals['instance_id'] = ctx.get('instance_id')
        return vals

    def check_mapping(self, vals):
        obj = False
        if 'warehouse_id' in vals and 'location_id' in vals and 'instance_id' in vals:
            obj = self.search([('warehouse_id', '=', vals.get('warehouse_id')), ('location_id', '=', vals.get(
                'location_id')), ('instance_id', '=', vals.get('instance_id'))], limit=1)
        return obj
