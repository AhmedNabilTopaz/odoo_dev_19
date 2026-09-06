# -*- coding: utf-8 -*-
from odoo import models


class AccountEdiFormat(models.Model):
    _inherit = 'account.edi.format'

    def _get_move_applicability(self, move):
        # EXTENDS l10n_eg_edi_eta
        # The eg_eta format is Egypt's strict B2B e-invoice schema. Individual
        # consumers (is_company=False) are handled entirely by our own
        # e-receipt flow (account_move.py -> action_post / send_eta_erecipt),
        # so this format must not claim applicability for them, or Odoo's
        # generic account_edi._post() will run the B2B _check_move_configuration
        # checks (address completeness, GS1/EGS barcode) against a B2C receipt.
        self.ensure_one()
        if self.code == 'eg_eta' and not move.partner_id.commercial_partner_id.is_company:
            return False
        return super()._get_move_applicability(move)