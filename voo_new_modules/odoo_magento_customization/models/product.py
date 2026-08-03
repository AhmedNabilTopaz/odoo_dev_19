# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import models, api

class ProductProduct(models.Model):
    _inherit = "product.product"

    def update_vals(self, vals, instance_id, create=False):
        if 'barcode' in vals and (not vals.get('barcode')):
            vals['barcode'] = None
        vals = super(ProductProduct, self).update_vals(vals, instance_id, create)
        return vals
