
from odoo import api, fields, models, _

class PurchaseOrder(models.Model):
    _inherit = "purchase.order.line"
    product_barcode = fields.Char(related="product_id.barcode", string="Barcode")
