# -*- coding: utf-8 -*-
##########################################################################
#
#  Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#  See LICENSE file for full copyright and licensing details.
#  License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from urllib.parse import quote
from odoo import api, fields, models

class ConnectorSnippet(models.TransientModel):
    _inherit = "connector.snippet"

    def _get_magento2_product_array(
            self,
            instance_id,
            channel,
            prod_obj,
            get_product_data,
            connection):
        getProductData = super(
            ConnectorSnippet,
            self)._get_magento2_product_array(
            instance_id,
            channel,
            prod_obj,
            get_product_data,
            connection)
        extension_attributes = getProductData.get('extension_attributes', {})
        extension_attributes.update({
            'website_ids': prod_obj.wk_websites_id.mapped('website_id')})
        getProductData['extension_attributes'] = extension_attributes
        if prod_obj._name == "product.product":
            special_price = self._update_product_specialPrice(
                    prod_obj.id)
            if special_price and special_price[0]['value']:
                getProductData['custom_attributes'] = getProductData['custom_attributes'] + special_price
        return getProductData

    @api.model
    def _update_product_specialPrice(self, odooId):
        ctx = dict(self.env.context or {})
        customAttributes=[]
        productObj = self.env['product.product'].with_context(ctx).browse(odooId)
        tmplObj = productObj.product_tmpl_id
        website_ids = tmplObj.wk_websites_id
        fixed_price = startDate = endDate = None
        for website_id in website_ids:
            store_rec = self.env['magento.store.view'].search([('website_id', '=', website_id.id)])
            if store_rec:
                storeCode = store_rec[0].code 
                if storeCode:
                    pricelists=self.env['product.pricelist.item'].search([('pricelist_id',"=",website_id.wk_special_pricelist.id)])
                    for pricelist in pricelists:
                        if not fixed_price:
                            if pricelist.product_id and pricelist.product_tmpl_id and pricelist.product_id.id == productObj.id:
                                fixed_price = pricelist.fixed_price
                                startDate = pricelist.date_start
                                endDate = pricelist.date_end
                                if not startDate:
                                    startDate=''
                                if not endDate:
                                    endDate=''
                            elif not pricelist.product_id and pricelist.product_tmpl_id and pricelist.product_tmpl_id.id == tmplObj.id:
                                fixed_price = pricelist.fixed_price
                                startDate = pricelist.date_start
                                endDate = pricelist.date_end
                                if not startDate:
                                    startDate=''
                                if not endDate:
                                    endDate=''
                    customAttributes = [
                        {
                            "attribute_code": "special_price",
                            "value": fixed_price
                        },
                        {
                            "attribute_code": "special_from_date",
                            "value": str(startDate)
                        },
                        {
                            "attribute_code": "special_to_date",
                            "value": str(endDate)
                        }
                    ]  
        return customAttributes
