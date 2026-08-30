from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    eta_item_code = fields.Char(string="ETA Item Code (EGS/GS1)")