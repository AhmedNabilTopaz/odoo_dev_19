# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


# Validate Purchase Order Quantity
class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        for picking in self:
            if any(m.quantity > m.product_uom_qty for m in picking.move_ids):
                raise ValidationError('The received order quantity is bigger than the requested quantity')
        return super().button_validate()

    # currency_id = fields.Many2one('res.currency')



