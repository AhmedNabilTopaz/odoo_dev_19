# -*- coding: utf-8 -*-
{
    'name': 'Topaz Voo',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Purchase',
    'license': 'OPL-1',
    'summary': 'Topaz VOO customizations for stock, POS, accounting and vending machines',
    'description': """
        Topaz VOO module providing:
        - Stock picking and move customizations
        - Vending machine POS integration
        - Account move notifications via Discuss
        - Product status and tag enhancements
        - Stock valuation layer extensions
        - Vending machine REST API
    """,
    'author': 'Topaz Smart',
    'website': 'https://topaz-smart.odoo.com/',
    'depends': [
        'base',
        'account',
        'stock',
        'stock_account',
        'stock_barcode',
        'purchase',
        'mail',
        'auth_api_key',
        'account_accountant',
        'report_xlsx',
        'account_reports',
        'point_of_sale',
        'analytic',
    ],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'data/discuss_channel.xml',
        'report/stock_report.xml',
        'report/purchase_reports.xml',
        'report/report_delivery_slip.xml',
        'views/purchase_views.xml',
        'views/res.config.settings_view.xml',
        'views/account_move_views.xml',
        'views/product_template.xml',
        'views/stock_picking.xml',
        # 'views/pos_order_form_view.xml',
        # 'views/vending_machine_views.xml',
        # 'views/stock_valuation_layer_tree.xml',
        'views/stock_picking_type.xml',
        'views/stock_moves_history_search_view.xml',
        'views/invoice_cancel_confirm_wizard.xml',
        'data/custom_aged_payable_report.xml',
    ],
    'assets': {
            'web.assets_backend': [
                # Ensure this path perfectly matches the folders inside your module!
                'topaz_voo_editing/static/src/po_form_controller_patch.js',
                'topaz_voo_editing/static/src/stock_barcode_overrides.scss',
                'topaz_voo_editing/static/src/stock_barcode_overrides.xml',
                'topaz_voo_editing/static/src/list_controller_patch.js',
            ],
        },

    'installable': True,
    'auto_install': False,
    'images': ['static/description/Banner.png'],
}