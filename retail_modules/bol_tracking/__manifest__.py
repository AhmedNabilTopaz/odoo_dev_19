# -*- coding: utf-8 -*-
{
    'name': 'Bill of Lading Tracking',
    'version': '19.0.1',
    'category': 'Inventory/Purchase',
    'summary': 'Track Bill of Lading from Purchase Order through Landed Costs to General Ledger',
    'author': 'Custom Development',
    'depends': [
        'purchase',
        'stock_landed_costs',
        'account',
        'account_reports',
    ],
    'data': [
        'security/ir.model.access.csv',
        'wizards/view_bol_cost_suggestion_wizard_form.xml',
        'views/purchase_order_views.xml',
        'views/stock_landed_cost_views.xml',
        'views/account_move_views.xml',
        'views/bol_general_ledger_report.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'bol_tracking/static/src/js/bol_search_filter.js',
            'bol_tracking/static/src/xml/bol_search_filter_templates.xml',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
