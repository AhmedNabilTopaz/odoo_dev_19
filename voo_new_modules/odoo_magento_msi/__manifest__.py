# -*- coding: utf-8 -*-
##########################################################################
# Author      : Webkul Software Pvt. Ltd. (<https://webkul.com/>)
# Copyright(c): 2015-Present Webkul Software Pvt. Ltd.
# All Rights Reserved.
#
#
#
# This program is copyright property of the author mentioned above.
# You can`t redistribute it and/or modify it.
#
#
# You should have received a copy of the License along with this program.
# If not, see <https://store.webkul.com/license.html/>
##########################################################################

{
    "name": "MOB MSI Extension",
    "summary": "MOB MSI Extension",
    "version": "5.0.2",
    "sequence": 1,
    "author": "Webkul Software Pvt. Ltd.",
    "license": "Other proprietary",
    "website": "https://store.webkul.com",
    "description": """
MOB MSI Extension

Synchronize stock from multiple odoo locations to magento sources.

MSI Features:

1. Manage Odoo warehouse, location and magento source mapping.
2. Sync stock from any odoo warehouse location to corresponding magento source
3. Sync shipment based on source mapping

This module works very well with latest version of magento 2.4.* and Odoo 19.0

                        """,
    "depends": ['odoo_magento_connect'],
    "data": [
        'security/ir.model.access.csv',
        
        'views/magento_source.xml'
    ],
    "pre_init_hook": "pre_init_check",
}
