import re

from odoo import api, fields, models

_ARABIC_RE = re.compile(u'[\u0600-\u08ff\ufb50-\ufdff\ufe70-\ufeff]')


class ResPartner(models.Model):
    _inherit = 'res.partner'

    hroof_translated_name = fields.Char(
        string='Translated Name (Reports)',
        translate=True,
        help='Optional Arabic/English translation of the partner name used first in HROOF PDF reports before cache/API.',
    )
    hroof_translated_address = fields.Char(
        string='Translated Address (Reports)',
        translate=True,
        help='Optional Arabic/English translation of the partner address used first in HROOF PDF reports before cache/API.',
    )
    hroof_translated_street = fields.Char(
        string='Translated Street (Reports)',
        translate=True,
    )
    hroof_translated_street2 = fields.Char(
        string='Translated Street 2 (Reports)',
        translate=True,
    )
    hroof_translated_city = fields.Char(
        string='Translated City (Reports)',
        translate=True,
    )

    _HROOF_TRANSLATION_FIELDS = (
        'hroof_translated_name',
        'hroof_translated_address',
        'hroof_translated_street',
        'hroof_translated_street2',
        'hroof_translated_city',
    )

    def update_field_translations(self, field_name, translations, source_lang=''):
        """Keep each translation language isolated for HROOF backing fields.

        Odoo's core ``update_field_translations`` injects the saved language
        value into the ``en_US`` base slot when that slot is still empty.  For
        these backup translation fields the source text lives in ``name`` /
        ``street`` / etc., so an empty ``en_US`` slot must stay empty instead
        of being filled with a translation typed for another language.
        """
        if field_name in self._HROOF_TRANSLATION_FIELDS and isinstance(translations, dict):
            translations = dict(translations)
            if 'en_US' not in translations:
                svc = self.env['hroof.translation.service']
                stored = svc.get_record_translations(self, field_name)
                base = stored.get('en_US')
                if not (isinstance(base, str) and base.strip()):
                    translations['en_US'] = ''
        return super().update_field_translations(field_name, translations, source_lang=source_lang)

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
        """Single-line address for HROOF report cards.

        Priority 1: Native ``hroof_translated_address`` (translate=True) when
        populated in the requested report language.
        Priority 2: Assembled address from standard partner fields (which QWeb
        subsequently passes through ``hroof_tr`` -> Cache -> API -> Fallback).
        """
        self.ensure_one()
        lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
        is_ar = lang.startswith('ar')
        svc = self.env['hroof.translation.service']

        def _pick_native(tr_field, fallback_val):
            # Explicit typed translation for this language wins verbatim;
            # otherwise fall back to the standard partner field.
            tr_val = svc.get_native_translation(self, tr_field, lang)
            if tr_val:
                return tr_val
            return (fallback_val or '').strip()

        tr_addr = svc.get_native_translation(self, 'hroof_translated_address', lang)
        if tr_addr:
            return tr_addr

        city = _pick_native('hroof_translated_city', self.city)
        zip_ = (self.zip or '').strip()
        state = (self.state_id.with_context(lang=lang).name or '').strip()
        country = (self.country_id.with_context(lang=lang).name or '').strip()

        raw_street = _pick_native('hroof_translated_street', self.street)
        raw_street2 = _pick_native('hroof_translated_street2', self.street2)
        address_lines = [ln for ln in (raw_street, raw_street2) if ln]
        if not is_ar:
            english_lines = [ln for ln in address_lines
                             if not self._hroof_is_arabic_text(ln)]
            selected_lines = english_lines or address_lines
        else:
            selected_lines = address_lines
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


class AccountAnalyticAccount(models.Model):
    _inherit = 'account.analytic.account'

    hroof_translated_name = fields.Char(
        string='Translated Name (Reports)',
        translate=True,
        help='Optional Arabic/English translation of the project/analytic account name used first in HROOF PDF reports before cache/API.',
    )

    def update_field_translations(self, field_name, translations, source_lang=''):
        if field_name == 'hroof_translated_name' and isinstance(translations, dict):
            translations = dict(translations)
            if 'en_US' not in translations:
                svc = self.env['hroof.translation.service']
                stored = svc.get_record_translations(self, field_name)
                base = stored.get('en_US')
                if not (isinstance(base, str) and base.strip()):
                    translations['en_US'] = ''
        return super().update_field_translations(field_name, translations, source_lang=source_lang)

    def get_hroof_translated_name(self):
        self.ensure_one()
        lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
        tr_name = self.env['hroof.translation.service'].get_native_translation(
            self, 'hroof_translated_name', lang,
        )
        if tr_name:
            return tr_name
        return self.display_name or self.name or ''