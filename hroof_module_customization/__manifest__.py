{
    'name': 'HROOF Module Customization',
    'version': '19.0.1.2.0',
    'author': 'Mohamed Azaz | Senior Odoo Developer',
    'category': 'Accounting/Reporting',
    'summary': 'Custom HROOF Tax Invoice, Purchase Order, Quotation, Delivery Note, Statement and Works Receipt printable reports',
    'description': """
Adds custom HROOF printable PDF reports:
- HROOF Tax Invoice (account.move)
- HROOF Delivery Note (account.move)
- Hroof P.O Report (purchase.order)
- Hroof Quotation Report (sale.order)
- Statement of Account
- Balance Confirmation
- Works Receipt & Acceptance Voucher (purchase.order)

Leaves the default Odoo reports untouched.
    """,
    'depends': [
        'account',
        'l10n_sa',
        'purchase',
        'sale',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/hroof_sequence.xml',
        'data/hroof_translation_glossary.xml',
        'views/hroof_translation_views.xml',
        'views/account_move.xml',
        'views/purchase_order.xml',
        'views/sale_order.xml',
        'views/res_partner_views.xml',
        'views/res_company_views.xml',
        'wizard/hroof_statement_wizard_views.xml',
        'wizard/hroof_balance_confirmation_wizard_views.xml',
        'views/hroof_print_buttons.xml',
        'report/report_paperformat.xml',
        'report/hroof_invoice_report.xml',
        'report/hroof_invoice_templates.xml',
        'report/hroof_statement_report.xml',
        'report/hroof_statement_templates.xml',
        'report/hroof_confirmation_report.xml',
        'report/hroof_confirmation_templates.xml',
        'report/hroof_po_report.xml',
        'report/hroof_po_templates.xml',
        'report/hroof_quotation_report.xml',
        'report/hroof_quotation_templates.xml',
        'report/hroof_receipt_report.xml',
        'report/hroof_receipt_templates.xml',
        'report/hroof_delivery_note_report.xml',
        'report/hroof_delivery_note_templates.xml',
        'report/hroof_credit_note_report.xml',
        'report/hroof_credit_note_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'hroof_module_customization/static/src/js/hroof_translation_button_patch.js',
            'hroof_module_customization/static/src/xml/hroof_translation_button_patch.xml',
        ],
        'web.report_assets_common': [
            'hroof_module_customization/static/src/img/background.png',
            'hroof_module_customization/static/src/css/hroof_quotation.css',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}
