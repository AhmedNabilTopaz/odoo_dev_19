# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import fields, models

class ConnectorInstance(models.Model):
    _inherit = "connector.instance"

    connector_extra_fee_product = fields.Many2one('product.product', string="Connector Extra Fee Product",domain="[('type', '=', 'service')]")
