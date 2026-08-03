from odoo import models, fields, api
from datetime import date, timedelta

class ProductAvailabilityDaily(models.Model):
    _name = "product.availability.daily"
    _description = "Daily On Hand Availability"
    _rec_name = "product_id"
    _auto = True
    _order = "date desc"

    product_id = fields.Many2one("product.product", required=True, index=True, ondelete="cascade")
    location_id = fields.Many2one("stock.location", required=True, index=True, ondelete="cascade")
    date = fields.Date(required=True, index=True)
    on_hand = fields.Float("On Hand Quantity", digits="Product Unit of Measure")

    _sql_constraints = [
        ('uniq_product_location_date', 'unique(product_id, location_id, date)',
         'Already computed for this product/location/date.')
    ]
