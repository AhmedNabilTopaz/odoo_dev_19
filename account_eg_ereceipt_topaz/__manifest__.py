# -*- coding: utf-8 -*-
{
    'name': "Egyptian Electronic Ereceipt Integration",

    'summary': """
        Egyptian Electronic Ereceipt Integration""",

    'description': """
        Egyptian Electronic Ereceipt Integration
    """,

    'author': "ISI",
    'Support': "info@isi-c.com",
    'Company': 'Integrated Software Island',
    'website': 'https://www.isi-c.com/',
    'category': 'Accounting',
    'version': '16.0.1',

    # any module necessary for this one to work correctly
    'depends': ['account'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        # 'views/pos_config.xml',
        # 'views/pos_branch.xml',
        # 'views/pos_order.xml',
        'views/res_config_settings_view.xml',
        'views/account_move_view.xml',
        'views/company.xml'
        # 'views/templates.xml',
    ],
    'assets': {
        # 'point_of_sale.assets': [
        #     'account_eg_ereceipt/static/src/js/PaymentScreen.js',
        #     'account_eg_ereceipt/static/src/js/pos.js',
        #     'account_eg_ereceipt/static/src/xml/OrderReceipt.xml',
        # ],
    }

}