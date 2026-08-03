# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.model_create_multi
    def create(self, vals):
        ctx = dict(self.env.context or {})
        instance_id = ctx.get('instance_id')
        quantity_array = []
        if 'magento2' in ctx:
            for val in vals:
                quantity_array = val.pop('quantity_array', {})
        product = super(ProductProduct, self).create(vals)
        if product and quantity_array and instance_id:
            self.env['connector.snippet'].update_quantity_per_source(
                product, quantity_array)
        return product
