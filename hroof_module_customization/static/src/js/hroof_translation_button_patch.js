/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { CharField } from "@web/views/fields/char/char_field";
import { TranslationButton } from "@web/views/fields/translation_button";

/**
 * Maps non-translatable core Char fields (which must stay VARCHAR for Odoo SQL
 * compatibility such as MIN(partner.name) in General Ledger / ZATCA) to their
 * translate=True JSONB backing fields so the native Odoo "EN" translate button
 * appears directly inside the existing Name / Address / Project inputs.
 */
const HROOF_TRANSLATION_FIELD_MAP = {
    "res.partner": {
        name: "hroof_translated_name",
        street: "hroof_translated_street",
        street2: "hroof_translated_street2",
        city: "hroof_translated_city",
    },
    "account.analytic.account": {
        name: "hroof_translated_name",
    },
};

function getBackingTranslationField(record, fieldName) {
    if (!record || !record.resModel) {
        return null;
    }
    const mapped = HROOF_TRANSLATION_FIELD_MAP[record.resModel]?.[fieldName];
    if (mapped && record.fields && mapped in record.fields) {
        return mapped;
    }
    return null;
}

patch(CharField.prototype, {
    get isTranslatable() {
        if (super.isTranslatable) {
            return true;
        }
        return Boolean(getBackingTranslationField(this.props.record, this.props.name));
    },
});

patch(TranslationButton.prototype, {
    onClick() {
        const { fieldName, record } = this.props;
        const backingField = getBackingTranslationField(record, fieldName);
        if (backingField) {
            this.translationDialog({ fieldName: backingField, record });
            return;
        }
        return super.onClick();
    },
});
