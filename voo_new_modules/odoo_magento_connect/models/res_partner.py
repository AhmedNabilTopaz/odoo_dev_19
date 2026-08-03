# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.model
    def update_customer_address(self, addressArray):
        odoo_id = 0
        ctx = dict(self.env.context or {})
        ecomm_customer_id = ctx.get('ecomm_customer_id')
        instance_id = ctx.get('instance_id')
        mage_address_id = ctx.get('mageAddressId')
        created_by = ctx.get('created_by')
        addressArray = self.customer_array(addressArray)
        mage_country = addressArray.get('country_id')
        mage_state = addressArray.get('state_id')
        mage_street = addressArray.get('street')
        mage_city = addressArray.get('city')
        mage_type = addressArray.get('type')
        odoo_cust_mappings_obj = self.env["connector.partner.mapping"].search(
            [("ecomm_id", "=", ecomm_customer_id), ("ecomm_address_id", "!=", "customer")])
        for customer_mapping_obj in odoo_cust_mappings_obj:
            odoo_cust_obj = customer_mapping_obj.name
            odoo_country = odoo_cust_obj.country_id.id
            odoo_state = odoo_cust_obj.state_id.id
            odoo_street = odoo_cust_obj.street
            odoo_city = odoo_cust_obj.city
            odoo_type = odoo_cust_obj.type
            if mage_country == odoo_country and mage_state == odoo_state and mage_type == odoo_type and mage_street == odoo_street and mage_city == odoo_city:
                odoo_id = customer_mapping_obj.odoo_id
                break
        if odoo_id > 0:
            odoo_resp = odoo_id
        else:
            odoo_resp = self.env["res.partner"].create(addressArray).id
            if odoo_resp:
                cust_mapping = {
                    'name': odoo_resp,
                    'odoo_id': odoo_resp,
                    'ecomm_id': ecomm_customer_id,
                    'ecomm_address_id': mage_address_id,
                    'created_by': created_by,
                    'instance_id': instance_id,
                }
                self.env["connector.partner.mapping"].create(cust_mapping)
        return odoo_resp
