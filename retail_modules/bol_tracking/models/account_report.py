# -*- coding: utf-8 -*-
from odoo import fields, models


class AccountReportBol(models.Model):
    """
    Extend account.report to add a dedicated BOL filter toggle.

    When ``filter_bol_search`` is True on a report definition, the JS layer
    renders a "Bill of Lading" button in the control panel. Clicking it reveals
    a text input whose value is stored in ``options['bol_search']`` and sent to
    the backend on every reload.
    """
    _inherit = 'account.report'

    filter_bol_search = fields.Boolean(
        string="Filter by Bill of Lading",
        default=False,
        help="When enabled, a dedicated BOL search input appears in the report "
             "control panel. The search filters account.move.line rows by the "
             "bill_of_lading field using ILIKE.",
    )