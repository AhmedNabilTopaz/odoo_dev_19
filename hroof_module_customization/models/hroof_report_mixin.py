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
        """Translate/transliterate a res.partner display_name using transliteration
        for individuals (is_company=False) and translation for companies."""
        if not partner:
            return ''
        name = partner.display_name or partner.name or ''
        if not name:
            return name
        mode = 'translate' if getattr(partner, 'is_company', False) else 'transliterate'
        return self.hroof_tr(name, mode=mode)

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
