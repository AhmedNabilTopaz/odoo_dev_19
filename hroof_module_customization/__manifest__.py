{
    'name': 'HROOF Module Customization',
    'version': '19.0.1.0.0',
    'author': 'Mohamed Azaz | Senior Odoo Developer',
    'category': 'Accounting/Reporting',
    'summary': 'Custom HROOF Tax Invoice, Purchase Order, Quotation and Statement printable reports',
    'description': """
Adds custom HROOF printable PDF reports:
- HROOF Tax Invoice (account.move)
- Hroof P.O Report (purchase.order)
- Hroof Quotation Report (sale.order)
- Statement of Account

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
        'views/account_move.xml',
        'views/purchase_order.xml',
        'views/sale_order.xml',
        'views/res_partner_views.xml',
        'views/hroof_print_buttons.xml',
        'wizard/hroof_statement_wizard_views.xml',
        'report/report_paperformat.xml',
        'report/hroof_invoice_report.xml',
        'report/hroof_invoice_templates.xml',
        'report/hroof_statement_report.xml',
        'report/hroof_statement_templates.xml',
        'report/hroof_po_report.xml',
        'report/hroof_po_templates.xml',
        'report/hroof_quotation_report.xml',
        'report/hroof_quotation_templates.xml',
    ],
    'assets': {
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
