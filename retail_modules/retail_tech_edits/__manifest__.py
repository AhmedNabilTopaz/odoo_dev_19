# -*- coding: utf-8 -*-
{
    'name': "Retail Tech Editing module ",
    'version': '19.0.1',
    'summary': """
        """,

    'description': """
    """,
    'author': "topaz team",
    'website': "https://www.topazsmart.com",
    'category': 'Sales',
    'license': 'OPL-1',

    'depends': ['stock', 'product_expiry', 'sale', 'purchase', 'account', 'account_accountant'],

    'data': [
        'security/groups.xml',
        'views/stock_move_line_inherit.xml',
        'views/valuation_inherit.xml',
        'views/stock_lot_tree_view.xml',
    ],

    'installable': True,
    'auto_install': False,
}
