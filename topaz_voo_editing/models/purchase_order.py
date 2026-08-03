# -*- coding: utf-8 -*-
from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    withholding_tax = fields.Float(
        string="Withholding Tax",
        compute='_compute_withholding_tax',
        store=False,
        default=0.0,
    )

    discount_amount = fields.Float(
        string="Discount Amount",
        compute='_compute_discount_amount',
        store=False,
        default=0.0,
    )

    @api.depends(
        'order_line.tax_ids',
        'order_line.tax_ids.amount',
        'order_line.price_subtotal',
    )
    def _compute_withholding_tax(self):
        for order in self:
            total = 0.0
            for line in order.order_line:
                for tax in line.tax_ids:
                    tax_name = (tax.name or '').lower()
                    if 'withholding' in tax_name:
                        total += line.price_subtotal * (tax.amount / 100)
            order.withholding_tax = -total

    @api.depends(
        'order_line.price_unit',
        'order_line.product_qty',
        'order_line.discount',
    )
    def _compute_discount_amount(self):
        for order in self:
            total = 0.0
            for line in order.order_line:
                total += line.price_unit * line.product_qty * line.discount / 100
            order.discount_amount = -total
