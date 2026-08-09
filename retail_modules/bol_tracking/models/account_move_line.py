# -*- coding: utf-8 -*-
from odoo import fields, models


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    bill_of_lading = fields.Char(
        string='Bill of Lading',
        store=True,
        index=True,
        readonly=True,
        help='Stamped from the Landed Cost line → PO line chain at validation time.',
    )