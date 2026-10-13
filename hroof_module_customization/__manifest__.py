{
    'name': 'HROOF Module Customization',
    'version': '19.0.1.0.0',
    'author': 'Mohamed Azaz | Senior Odoo Developer',
    'category': 'Accounting/Reporting',
    'summary': 'Custom HROOF Tax Invoice printable report for Customer Invoices',
    'description': """
Adds an additional "HROOF Tax Invoice" PDF report to Customer Invoices (account.move).
Leaves the default Odoo invoice report untouched.
    """,
    'depends': [
        'account',
        'l10n_sa',
        'purchase',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/account_move.xml',
        'views/res_partner_views.xml',
        'wizard/hroof_statement_wizard_views.xml',
        'report/report_paperformat.xml',
        'report/hroof_invoice_report.xml',
        'report/hroof_invoice_templates.xml',
        'report/hroof_statement_report.xml',
        'report/hroof_statement_templates.xml',
        'report/hroof_po_report.xml',
        'report/hroof_po_templates.xml',
    ],
    'assets': {
        'web.report_assets_common': [
            'hroof_module_customization/static/src/img/background.png',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}