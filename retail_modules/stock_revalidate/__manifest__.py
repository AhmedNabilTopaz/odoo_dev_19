{
    'name': 'Stock Transfer Re-validate',
    'version': '19.0.1',
    'summary': 'Add Re-validate button to stock transfers to change effective date and recompute',
    'category': 'Inventory/Inventory',
    'author': 'Custom',
    'depends': ['stock', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/stock_picking_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
