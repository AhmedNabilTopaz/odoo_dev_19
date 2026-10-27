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


class HroofReportLangMixin(models.AbstractModel):
    _name = 'hroof.report.lang.mixin'
    _description = 'HROOF report language-specific print helper'

    HROOF_LANG_AR = 'ar_001'
    HROOF_LANG_EN = 'en_US'

    def _hroof_print(self, report_xmlid, lang):
        return self.env.ref(report_xmlid).with_context(lang=lang).report_action(self)
