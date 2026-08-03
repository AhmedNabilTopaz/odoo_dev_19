from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def _get_stock_barcode_data(self):
        """Override to add vendor information and product barcode to each line"""
        _logger.info("=== VENDOR INFO: _get_stock_barcode_data called for picking %s ===", self.name)

        # Call parent method
        data = super()._get_stock_barcode_data()

        # Add vendor name and barcode to each line
        for line_data in data.get('records', {}).get('stock.move.line', []):
            vendor_name = False
            purchase_order = False
            product_barcode = False

            # First: Check if there's a purchase order
            if self.purchase_id:
                vendor_name = self.purchase_id.partner_id.name
                purchase_order = self.purchase_id.name
                _logger.info("Line %s: Found PO vendor %s", line_data.get('id'), vendor_name)

            # Second: Check product's supplier
            if not vendor_name:
                product_id = line_data.get('product_id')
                if product_id:
                    product = self.env['product.product'].browse(product_id)
                    if product.seller_ids:
                        vendor_name = product.seller_ids[0].partner_id.name
                        _logger.info("Line %s: Found product vendor %s", line_data.get('id'), vendor_name)

            # Third: Check partner on picking
            if not vendor_name and self.partner_id:
                vendor_name = self.partner_id.name
                _logger.info("Line %s: Found picking partner %s", line_data.get('id'), vendor_name)

            # Get product barcode from product.template
            product_id = line_data.get('product_id')
            if product_id:
                product = self.env['product.product'].browse(product_id)
                if product.product_tmpl_id and product.product_tmpl_id.barcode:
                    product_barcode = product.product_tmpl_id.barcode
                    _logger.info("Line %s: Found product barcode %s", line_data.get('id'), product_barcode)

            # Add vendor info and barcode to line data
            line_data['vendor_name'] = vendor_name or False
            line_data['purchase_order'] = purchase_order or False
            line_data['product_barcode'] = product_barcode or False

        _logger.info("Vendor info and barcode added to all lines")
        return data