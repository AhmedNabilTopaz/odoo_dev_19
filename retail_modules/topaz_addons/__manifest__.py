# -*- coding: utf-8 -*-
{
    'name': "Topaz Editing module",
    'version': '19.0.0',
    'summary': """
        """,

    'description': """
    """,
    'price': 000,
    'currency': 'EUR',
    'author': "topaz team",
    'website': "https://www.topazsmart.com",
    'category': 'Sales',
    'license': 'OPL-1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail', 'stock', 'sale'],

    # always loaded
    'data': [
        # 'security/ir.models.access.csv',
        'views/views.xml',
        # 'views/templates.xml',
        'reports/sale_report_inherit.xml',
        'reports/action_report_custody.xml',
        'reports/action_report_custody_view.xml'

    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'topaz_addons/views/templates.xml',
        ],
    },
    'installable': True,

    'auto_install': False,
}
