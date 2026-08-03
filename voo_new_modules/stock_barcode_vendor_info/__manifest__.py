{
    'name': 'Stock Barcode Vendor Info',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Display Vendor and Purchase Order in Barcode Interface',
    'description': """
        This module extends the stock barcode interface to display:
        - Vendor name
        - Purchase Order reference
        For incoming shipments linked to purchase orders.
    """,
    'depends': [
        'stock_barcode',
        'purchase_stock',
    ],
    'data': [
        'views/stock_barcode_view.xml',
],
    'assets': {
        'web.assets_backend': [
            'stock_barcode_vendor_info/static/src/components/main.xml',
            'stock_barcode_vendor_info/static/src/models/barcode_picking_model.js',
            'stock_barcode_vendor_info/static/src/scss/barcode_vendor_info.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
