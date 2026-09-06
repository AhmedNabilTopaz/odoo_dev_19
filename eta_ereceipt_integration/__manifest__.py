{
    'name': 'ETA e-Receipt Integration (Backend)',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Submit B2C e-Receipts directly from Invoices to the Egyptian Tax Authority',
    'description': """
        This module allows the submission of electronic receipts directly from the backend 
        Odoo invoicing system to the ETA, acting as a software issuing endpoint.
    """,
    'depends': ['base', 'account', 'stock','account_edi','l10n_eg_edi_eta'],
    'data': [
        'security/ir.model.access.csv',
        # 'views/res_company_views.xml',
        'views/account_move_views.xml',
        'views/res_config_settings_views.xml',
        'views/product_views.xml',
        'views/accounting_move.xml'
        # We will add security and other views in the next steps
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}