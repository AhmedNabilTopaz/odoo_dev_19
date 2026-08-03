# -*- coding: utf-8 -*-
##########################################################################
#
#  Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#  See LICENSE file for full copyright and licensing details.
#  License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, fields, models

class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.model_create_multi
    def create(self, vals_list):
        wkPriceList = []
        wkSpecialPriceList=[]
        if 'magento2' in self.env.context:
            for val in vals_list:
                wkPriceList = val.pop("wk_price_list", False)
                wkSpecialPriceList = val.pop("wk_special_price_list", False)
        productObj = super(ProductProduct, self).create(vals_list)
        productObj.updateMagento2PriceList(wkPriceList, wkSpecialPriceList)
        return productObj

    def write(self, vals):
        wkPriceList = []
        wkSpecialPriceList=[]
        if 'magento2' in self.env.context:
            wkPriceList = vals.pop("wk_price_list", False)
            wkSpecialPriceList = vals.pop("wk_special_price_list", False)
        res = super(ProductProduct, self).write(vals)
        self.updateMagento2PriceList(wkPriceList, wkSpecialPriceList)
        return res

    def updateMagento2PriceList(self, wkPriceList, wkSpecialPriceList):
        ctx = dict(self.env.context or {})
        if wkPriceList and wkSpecialPriceList:
            instanceId = ctx.get('instance_id')
            self.manageMagento2Pricelist(self._ids, wkPriceList, wkSpecialPriceList, instanceId)
        return True

    @api.model
    def manageMagento2Pricelist(self, prodIds, wkPriceList, wkSpecialPriceList, instanceId):
        magWebModel = self.env['magento.website']
        for websiteId, websitePrice in wkPriceList.items():
            mappedWebsiteObj = magWebModel.search([
                ('website_id', '=', int(websiteId)),
                ('instance_id', '=', instanceId)
            ], limit=1)
            if mappedWebsiteObj:
                websitePriceListId = mappedWebsiteObj.wk_pricelist.id
                self.createMagento2Pricelist(
                    websitePriceListId, websitePrice, prodIds)
        
        for websiteId, websitePrice in wkSpecialPriceList.items():
            mappedWebsiteObj = magWebModel.search([
                ('website_id', '=', int(websiteId)),
                ('instance_id', '=', instanceId)
            ], limit=1)
            if mappedWebsiteObj:
                websitePriceListId = mappedWebsiteObj.wk_special_pricelist.id
                date_start = websitePrice.get('from','')
                date_end = websitePrice.get('to','')
                self.createMagento2Pricelist(
                    websitePriceListId, websitePrice.get('price'), prodIds, date_start, date_end)

    @api.model
    def createMagento2Pricelist(self, websitePriceListId, websitePrice, prodIds, date_start=None, date_end=None):
        pricelistItemModel = self.env['product.pricelist.item']
        if websitePriceListId:
            pricelistItemObj = pricelistItemModel.search([
                ('pricelist_id', '=', websitePriceListId),
                ('product_id', 'in', prodIds)
            ])
            if pricelistItemObj:
                if websitePrice: 
                    item_data= {
                            'fixed_price': websitePrice,
                            # 'product_tmpl_id':prodIds.id,
                            'date_start':date_start,
                            'date_end':date_end
                        }
                    if not date_start:
                        del item_data['date_start']
                    if not date_end:
                        del item_data['date_end']
                    
                    pricelistItemObj.write(item_data
                    )
                existProIds = pricelistItemObj.mapped('product_id.id')
            else:
                existProIds = []

            remainProdIds = list(set(prodIds) - set(existProIds))
            for productId in remainProdIds:
                data=dict(
                    pricelist_id=websitePriceListId,
                    product_id=productId,
                    fixed_price=websitePrice,
                    applied_on='0_product_variant',
                    date_start=date_start,
                    date_end=date_end
                )
                if not date_start:
                    del data['date_start']
                if not date_end:
                    del data['date_end']
                pricelistItemModel.create(data)
        return True

    def update_vals(self, vals, instance_id, create=False):
        ctx = dict(self.env.context or {})
        if 'magento2' in ctx and 'wk_website_ids' in vals:
            wkWebsitesId = vals.pop('wk_website_ids', [])
            if wkWebsitesId:
                odooIds = self.env['magento.website'].search([
                    ('website_id', 'in', wkWebsitesId),
                    ('instance_id', '=', instance_id)
                ]).ids
            else:
                odooIds = []
            vals['wk_websites_id'] = [(6, 0, odooIds)]
        return super(ProductProduct, self).update_vals(vals, instance_id, create)
