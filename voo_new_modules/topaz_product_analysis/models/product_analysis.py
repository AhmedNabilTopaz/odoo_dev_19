from odoo import models, fields, api


class ProductAnalysisReport(models.Model):
    _name = 'product.analysis.report'
    _description = 'Product Analysis Report'
    _auto = False
    _table = "product_analysis_report_topaz"

    id = fields.Integer(string='ID', readonly=True)
    location_id = fields.Many2one('stock.location', string='Location')
    product_id = fields.Many2one('product.product', string='Product')
    # default_code = fields.Char(string='Product Code')
    barcode = fields.Char(string='SKU')
    first_transfer_date = fields.Date(string='First Transfer/Purchase Date')
    last_transfer_date = fields.Date(string='Last Transfer/Purchase Date')
    days_since_first_receiving = fields.Integer(string='Days Since First Receiving', readonly=True)
    days_since_last_receiving = fields.Integer(string='Days Since Last Receiving', readonly=True)
    sold_qty_1_28 = fields.Float(string='Sold Last 1–28 Days')
    sold_qty_29_59 = fields.Float(string='Sold 29–59 Days Ago')
    sold_qty_60_90 = fields.Float(string='Sold 60–90 Days Ago')
    avail_percent_1_28 = fields.Float(string='Availability % 1–28 Days')
    avail_percent_29_59 = fields.Float(string='Availability % 29–59 Days')
    avail_percent_60_90 = fields.Float(string='Availability % 60–90 Days')
    current_stock_qty = fields.Float(string='Current Stock Quantity')
    wac = fields.Float(string='W.A.C', compute='_compute_wac', store=False)

    def init(self):
        """Initialize the SQL view"""
        # Your existing SQL view creation code here
        # (the SQL from above without WAC field)
        pass

    @api.depends('product_id')
    def _compute_wac(self):
        for record in self:
            if record.product_id:
                record.wac = record.product_id.standard_price or 0
            else:
                record.wac = 0