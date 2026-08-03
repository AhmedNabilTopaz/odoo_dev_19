# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################


{
    'name': 'Magento Bridge Customization',
    'category': 'Bridge Module',
    'author': 'Webkul Software Pvt. Ltd.',
    'website': 'https://store.webkul.com/Magento-OpenERP-Bridge.html',
    "license": "Other proprietary",
    'version': '1.0',
    'description': """
        syncs the Extra Fee when the order is synched from magento to odoo and it contains the extra field .
    """,
    'images': [],
    'depends': [
        'odoo_magento_connect'
            ],
    'data': [
        'views/sale_order.xml'
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
    'sequence':1
}
