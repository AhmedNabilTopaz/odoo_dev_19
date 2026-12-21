import re

from odoo import api, models

_ARABIC_RE = re.compile(u'[\u0600-\u08ff\ufb50-\ufdff\ufe70-\ufeff]')


class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.model
    def _hroof_is_arabic_text(self, text):
        """True when the string contains Arabic-script characters."""
        return bool(text) and bool(_ARABIC_RE.search(text))

    @staticmethod
    def _hroof_edit_distance(a, b):
        """Damerau-Levenshtein (OSA) distance.

        Counts an adjacent swap as a single edit, so variants such as
        "Ryiadh" -> "Riyadh" are treated as typos of one another.
        """
        la, lb = len(a), len(b)
        d = [[0] * (lb + 1) for _ in range(la + 1)]
        for i in range(la + 1):
            d[i][0] = i
        for j in range(lb + 1):
            d[0][j] = j
        for i in range(1, la + 1):
            for j in range(1, lb + 1):
                cost = 0 if a[i - 1] == b[j - 1] else 1
                d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
                if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                    d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
        return d[la][lb]

    def get_hroof_name_dir(self):
        """'rtl' when the display name contains Arabic script, else 'ltr'."""
        self.ensure_one()
        return 'rtl' if self._hroof_is_arabic_text(self.display_name) else 'ltr'

    def get_hroof_address(self):
        """Single-line English address for the PO cards.

        Produces e.g. "Thumama Street, Riyadh 13315, Saudi Arabia" from the
        stored partner fields, tolerating common data quirks (a postcode stub
        at the start of the street, a city spelling variant of the state, or a
        city already embedded in the street) without writing to the database.
        """
        self.ensure_one()
        city = (self.city or '').strip()
        zip_ = (self.zip or '').strip()
        state = (self.state_id.name or '').strip()
        country = (self.country_id.name or '').strip()

        # Prefer English street lines when present; if only Arabic street lines
        # exist, retain them so English report rendering can translate them.
        address_lines = [ln for ln in (self.street, self.street2) if ln]
        english_lines = [ln for ln in address_lines
                         if not self._hroof_is_arabic_text(ln)]
        selected_lines = english_lines or address_lines
        street = (selected_lines[0] if selected_lines else '').strip()
        street2 = (selected_lines[1] if len(selected_lines) > 1 else '').strip()

        # postcode often repeated at the start of the street ("13315 thumama street")
        if zip_ and street.startswith(zip_):
            street = street[len(zip_):].strip(' ,')
        if street and street.islower():
            street = street.title()
        # prefer the state spelling when the city looks like a typo of it ("Ryiadh" -> "Riyadh")
        if city and state and city.lower() != state.lower() \
                and self._hroof_edit_distance(city.lower(), state.lower()) <= 1:
            city = state

        loc = city or state
        if zip_:
            loc = ('%s %s' % (loc, zip_)).strip()
        parts = [street, street2, loc, country]
        # a single-line street that already contains the city must not repeat it
        if city and city.lower() in (street or '').lower():
            extra = [zip_] if (zip_ and zip_ not in street) else []
            parts = [street, street2] + extra + [country]
        return ', '.join(p for p in parts if p)

    def action_open_statement_wizard(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Statement of Account',
            'res_model': 'hroof.statement.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_partner_id': self.commercial_partner_id.id,
                'default_company_id': self.env.company.id,
            },
        }

    def action_open_balance_confirmation_wizard(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Balance Confirmation',
            'res_model': 'hroof.balance.confirmation.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_partner_id': self.commercial_partner_id.id,
                'default_company_id': self.env.company.id,
            },
        }