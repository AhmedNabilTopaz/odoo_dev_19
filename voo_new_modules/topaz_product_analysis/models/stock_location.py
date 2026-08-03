from odoo import models,fields

class StockLocation(models.Model):
    _inherit = 'stock.location'

    product_analysis = fields.Boolean(string='Product Analysis')