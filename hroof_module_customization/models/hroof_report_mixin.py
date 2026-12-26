from odoo import models


class HroofReportLabelMixin(models.AbstractModel):
    _name = 'hroof.report.label.mixin'
    _description = 'HROOF report label translation helper'

    def hroof_label(self, text):
        """Translate a report label into the language the report is rendered in.

        Called from the QWeb templates so the *code* translation mechanism is
        used: the English string is the key, ``env._`` resolves the module from
        this method and the language from the rendering environment (which the
        reports force to the user's UI language).  This keeps every label out
        of hard-coded markup and makes it follow the report language.
        """
        return self.env._(text)

    def _hroof_is_arabic_lang(self):
        lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
        return lang.startswith('ar')

    def hroof_tr(self, value, mode='translate'):
        """Translate or transliterate dynamic values to match the report language.

        - In English reports: translates Arabic dynamic values -> English.
        - In Arabic reports: translates English dynamic values -> Arabic.
        - Never mutates source records; always falls back to ``value`` on error.
        """
        if not value or not isinstance(value, str):
            return value
        if self._hroof_is_arabic_lang():
            source_lang, target_lang = 'en', 'ar'
        else:
            source_lang, target_lang = 'ar', 'en'
        return self.env['hroof.translation.service'].translate_text(
            value, mode=mode, source_lang=source_lang, target_lang=target_lang,
        )

    def hroof_tr_partner_name(self, partner):
        """Translate/transliterate a res.partner display_name.

        Priority:
        1. Native ``hroof_translated_name`` (translate=True) in the report language.
        2. Persistent cache / glossary / API (or local transliteration for individuals).
        3. Fallback to original name.
        """
        if not partner:
            return ''
        lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
        svc = self.env['hroof.translation.service']
        if 'hroof_translated_name' in partner._fields:
            tr_name = svc.get_native_translation(partner, 'hroof_translated_name', lang)
            if tr_name:
                return tr_name

        name = partner.display_name or partner.name or ''
        if not name:
            return name
        mode = 'translate' if getattr(partner, 'is_company', False) else 'transliterate'
        return self.hroof_tr(name, mode=mode)

    def hroof_tr_line_name(self, line):
        """Translate a document line description (invoice, credit note, DN, PO, SO).

        Priority:
        1. Native ``product.template.name`` (translate=True) in the report language
           when the line uses the product's name (exact, ``[CODE] name``, or
           ``name\\ndescription`` across any active language).
        2. Persistent cache / glossary / API via ``hroof_tr(line.name)``.
        3. Fallback to original ``line.name``.
        """
        if not line:
            return ''
        raw_name = (line.name or '').strip()
        product = getattr(line, 'product_id', False)
        if product:
            lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
            svc = self.env['hroof.translation.service']
            tmpl = product.product_tmpl_id
            stored = svc.get_record_translations(tmpl, 'name')

            # Native translation explicitly stored (through the Translate dialog
            # or write) for the report language is authoritative and returned
            # verbatim.  Pure-Arabic content in the en_US base slot is treated as
            # untranslated source so English reports still use cache/API.
            prod_target = svc.get_native_translation(tmpl, 'name', lang)
            if prod_target:
                has_explicit_translation = any(
                    key != 'en_US' and isinstance(val, str) and val.strip()
                    for key, val in stored.items()
                )
                active_langs = self.env['res.lang'].sudo().search([('active', '=', True)]).mapped('code')
                if not active_langs:
                    active_langs = ['en_US', 'ar_001']
                known = set()
                for lcode in active_langs:
                    tname = (tmpl.with_context(lang=lcode).name or '').strip()
                    dname = (product.with_context(lang=lcode).display_name or '').strip()
                    if tname:
                        known.add(tname)
                    if dname:
                        known.add(dname)
                for value in stored.values():
                    if isinstance(value, str) and value.strip():
                        known.add(value.strip())

                code = (product.default_code or '').strip()
                code_prefix = f'[{code}] ' if code else ''

                def _strip_code(text):
                    if code_prefix and text.startswith(code_prefix):
                        return text[len(code_prefix):].strip()
                    return text.strip()

                # Multi-line "Product Name\nExtra description..."
                if '\n' in raw_name:
                    first_line, rest = raw_name.split('\n', 1)
                    first_clean = first_line.strip()
                    if has_explicit_translation or _strip_code(first_clean) in known:
                        prefix = f'{code_prefix}{prod_target}' if (code_prefix and first_clean.startswith(code_prefix)) else prod_target
                        return f'{prefix}\n{self.hroof_tr(rest)}' if rest.strip() else prefix
                elif has_explicit_translation or not raw_name or _strip_code(raw_name) in known:
                    if code_prefix and raw_name.startswith(code_prefix):
                        return f'{code_prefix}{prod_target}'
                    return prod_target
        return self.hroof_tr(line.name or '')

    def hroof_tr_contact(self, value):
        """Translate mixed contact strings ('Name · Phone') by transliterating
        only the name portion while keeping phone digits verbatim."""
        if not value or not isinstance(value, str):
            return value
        if self._hroof_is_arabic_lang():
            source_lang, target_lang = 'en', 'ar'
        else:
            source_lang, target_lang = 'ar', 'en'
        return self.env['hroof.translation.service'].translate_contact(
            value, source_lang=source_lang, target_lang=target_lang,
        )


class HroofReportLangMixin(models.AbstractModel):
    _name = 'hroof.report.lang.mixin'
    _description = 'HROOF report language-specific print helper'

    HROOF_LANG_AR = 'ar_001'
    HROOF_LANG_EN = 'en_US'

    def _hroof_print(self, report_xmlid, lang):
        return self.env.ref(report_xmlid).with_context(lang=lang).report_action(self)
