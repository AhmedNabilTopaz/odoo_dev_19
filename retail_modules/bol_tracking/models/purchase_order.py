# -*- coding: utf-8 -*-
from odoo import fields, models


class PurchaseOrder(models.Model):
    """Extend Purchase Order with Bill of Lading field.

    This is the **source of truth** for the BOL reference.
    All downstream models (Landed Cost, Account Move, Account Move Line)
    inherit this value automatically via related fields.
    """

    _inherit = 'purchase.order'

    bill_of_lading = fields.Char(
        string='Bill of Lading',
        help=(
            'Enter the Bill of Lading reference number for this shipment. '
            'This value will propagate automatically to the linked Landed Cost, '
            'Journal Entries, and all Journal Entry Lines for General Ledger filtering.'
        ),
        copy=False,
        tracking=True,  # Log changes in the chatter
    )
