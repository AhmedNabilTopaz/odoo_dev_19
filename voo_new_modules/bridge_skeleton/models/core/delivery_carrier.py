# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, models
from .res_partner import _unescape


class DeliveryCarrier(models.Model):
    _inherit = 'delivery.carrier'

    @api.model_create_multi
    def create(self, vals):
        ctx = dict(self.env.context or {})
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        if any(key in ctx for key in ecomm_channels):
            for val in vals:
                val['name'] = _unescape(val['name'])
                prodObj = self.env['product.product'].create({
                    'name': val['name'],
                    'type': 'service'
                })
                val['product_id'] = prodObj.id
        return super().create(vals)
