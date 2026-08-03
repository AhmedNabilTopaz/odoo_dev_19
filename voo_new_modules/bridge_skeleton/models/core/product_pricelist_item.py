# -*- coding: utf-8 -*-
##############################################################################
# Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
# See LICENSE file for full copyright and licensing details.
# License URL : <https://store.webkul.com/license.html/>
##############################################################################

from odoo import models


class PricelistItem(models.Model):
    _inherit = 'product.pricelist.item'

    def write(self, vals):
        ctx = dict(self.env.context or {})
        ecomm_channels = dict(
            self.env['connector.snippet']._get_ecomm_extensions()).keys()
        current_channel = [key for key in ctx if key in ecomm_channels]

        tmpl_connector_mappings = self.product_tmpl_id.connector_mapping_ids | \
            self.product_id.product_tmpl_id.connector_mapping_ids

        tmpl_connector_mappings.filtered(
            lambda m: m.ecommerce_channel not in current_channel
        ).write({'need_sync': 'yes'})

        self.product_id.connector_mapping_ids.filtered(
            lambda m: m.ecommerce_channel not in current_channel
        ).write({'need_sync': 'yes'})

        return super().write(vals)
