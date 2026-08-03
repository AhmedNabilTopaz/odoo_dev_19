# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, fields, models


class ConnectorProductMapping(models.Model):
    _inherit = "connector.product.mapping"

    magento_stock_id = fields.Integer(string='Magento Stock Item Id')

    def update_vals(self, vals):
        ctx = dict(self.env.context or {})
        if ctx.get('magento_stock_id'):
            vals['magento_stock_id'] = ctx.get('magento_stock_id')
        return super(ConnectorProductMapping, self).update_vals(vals)

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        for val in vals_list:
            if val.get('odoo_id'):
                ctx = dict(self.env.context or {})
                template_obj = self.env['product.product'].browse(
                    val.get('odoo_id')).product_tmpl_id
                if not template_obj.attribute_line_ids:
                    odooMapDict = {
                        'name': template_obj.id,
                        'odoo_id': template_obj.id,
                        'ecomm_id': val.get('ecomm_id'),
                        'instance_id': ctx.get('instance_id'),
                        'created_by': 'Manual Mapping'
                    }
                    self.env['connector.template.mapping'].create(odooMapDict)
        return res
