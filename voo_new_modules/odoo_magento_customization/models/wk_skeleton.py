# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import models, api

class WkSkeleton(models.TransientModel):
    _inherit = "wk.skeleton"

    @api.model
    def get_default_virtual_product_id(self, order_line, instance_id):
        odoo_product_id = False
        virtual_name = order_line.get('name')[:1]

        if virtual_name == 'E':
            connection_obj = self.env['connector.instance'].browse(instance_id)
            odoo_product_obj = connection_obj.connector_extra_fee_product

            if odoo_product_obj:
                odoo_product_id = odoo_product_obj.id
            else:
                odoo_product_id = self.env['product.product'].create({
                    'sale_ok' : False,
                    'name' : order_line.get('name', 'Extra fee'),
                    'type' : 'service',
                    'list_price' : 0.0,
                    'description': 'Service Type product used by Magento Odoo Bridge for Extra Fee Purposes'
                }).id
                connection_obj.connector_extra_fee_product = odoo_product_id
        else:
            odoo_product_id = super(WkSkeleton,self).get_default_virtual_product_id(order_line, instance_id)

        return odoo_product_id