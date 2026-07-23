# models/product_product.py
from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    brand = fields.Char(string='Brand')
    model = fields.Char(string='Model')