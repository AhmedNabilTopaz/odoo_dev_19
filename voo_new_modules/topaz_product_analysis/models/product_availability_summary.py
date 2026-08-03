from odoo import models, fields

class ProductAvailabilitySummary(models.Model):
    _name = "product.availability.summary"
    _description = "Product Availability Summary"
    _auto = False
    _rec_name = "product_id"

    product_id = fields.Many2one("product.product", string="Product", readonly=True)
    location_id = fields.Many2one("stock.location", string="Location", readonly=True)

    avail_percent_1_28 = fields.Float("Availability % (1–28 Days)", readonly=True)
    avail_percent_29_59 = fields.Float("Availability % (29–59 Days)", readonly=True)
    avail_percent_60_90 = fields.Float("Availability % (60–90 Days)", readonly=True)

    zero_days_1_28 = fields.Integer("Zero Days (1–28)", readonly=True)
    zero_days_29_59 = fields.Integer("Zero Days (29–59)", readonly=True)
    zero_days_60_90 = fields.Integer("Zero Days (60–90)", readonly=True)

