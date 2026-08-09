# -*- coding: utf-8 -*-
from odoo import fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    bill_of_lading = fields.Char(
        string='Bill of Lading',
        store=True,
        copy=True,
        help='Enter the Bill of Lading for this line. Each line can have a different BOL.',
    )