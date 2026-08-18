# -*- coding: utf-8 -*-
import logging
from datetime import datetime
from odoo import fields, models, _
import pytz
from pytz import timezone
from datetime import timedelta

_logger = logging.getLogger(__name__)

def _get_seller_uom(seller):
    # Try direct UoM fields on product.supplierinfo
    for field_name in ('product_uom_id', 'uom_id', 'product_uom'):
        if field_name in seller._fields:
            return seller[field_name]
    # Fallback to product template UoM
    tmpl = seller.product_tmpl_id
    if tmpl:
        for field_name in ('uom_po_id', 'uom_id', 'product_uom'):
            if field_name in tmpl._fields:
                return tmpl[field_name]
    return False


def _filter_branch_locations(locations):
    """Exclude Return/Old/Van-sale locations, keeping only the real branch locations.

    Client request: any location whose name contains 'return' (in any casing,
    with or without a hyphen, e.g. 'ALMZFC-RETURN', 'GUNAFC-Return'), that is
    prefixed with 'Old' (e.g. 'Old BHFC-RETURN'), or that ends with 'VM'
    (e.g. 'GUNAVM', 'SAHVM' - van-sale locations) should not get its own
    report column.
    """
    return locations.filtered(
        lambda loc: 'return' not in (loc.name or '').lower()
        and not (loc.name or '').lower().startswith('old ')
        and not (loc.name or '').lower().endswith('vm')
    )


def _filter_return_locations(locations):
    """Keep only the Return locations (e.g. 'ALMZFC-RETURN', 'GUNAFC-Return'),
    excluding the legacy 'Old ...' return locations.
    """
    return locations.filtered(
        lambda loc: 'return' in (loc.name or '').lower()
        and not (loc.name or '').lower().startswith('old ')
    )

class AllProductMovesReportXlsx(models.AbstractModel):
    _name = 'report.inv_current_stock_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        stock_quant_obj = self.env['stock.quant']
        product_obj = self.env['product.product']
        product_data = product_obj.search(domain=[])
        stock_location_data = _filter_branch_locations(stock_location_obj.search(
            domain=[('usage', '=', 'internal')]))

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:O', 20)

        sheet.write("A1", "Last ordered date", left_format)
        sheet.write("B1", "Last Received Date", left_format)
        sheet.write("C1", "Category", left_format)
        sheet.write("D1", "Vendor Name", left_format)
        sheet.write("E1", "Vendor Min Qty", left_format)
        sheet.write("F1", "Vendor UOM", left_format)
        sheet.write("G1", "Vendor Price", left_format)
        sheet.write("H1", "Barcode", left_format)
        sheet.write("I1", "Product Name", left_format)
        sheet.write("J1", "Internal Reference", left_format)
        sheet.write("K1", "Status", left_format)
        sheet.write("L1", "UOM", left_format)
        sheet.write("M1", "Cost price", left_format)
        sheet.write("N1", "VAT", left_format)
        sheet.write("O1", "Selling price", left_format)

        stock_columns = 15
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name, left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        # Query optimization: pre-fetch last ordered dates for sales orders
        so_dates = {}
        if product_data:
            self.env.cr.execute("""
                SELECT sol.product_id, MAX(so.date_order) AS max_date
                FROM sale_order_line sol
                JOIN sale_order so ON sol.order_id = so.id
                WHERE so.state = 'sale' AND sol.product_id IN %s
                GROUP BY sol.product_id
            """, [tuple(product_data.ids)])
            so_dates = {r[0]: r[1] for r in self.env.cr.fetchall()}

        # Query optimization: pre-fetch last received dates for purchase orders
        po_dates = {}
        if product_data:
            self.env.cr.execute("""
                SELECT pol.product_id, MAX(po.date_order) AS max_date
                FROM purchase_order_line pol
                JOIN purchase_order po ON pol.order_id = po.id
                WHERE po.state = 'purchase' AND pol.product_id IN %s
                GROUP BY pol.product_id
            """, [tuple(product_data.ids)])
            po_dates = {r[0]: r[1] for r in self.env.cr.fetchall()}

        # Query optimization: batch fetch stock quants
        quant_map = {}
        if product_data and stock_location_data:
            quants = stock_quant_obj.search([
                ('product_id', 'in', product_data.ids),
                ('location_id', 'in', stock_location_data.ids)
            ])
            for q in quants:
                key = (q.product_id.id, q.location_id.name)
                quant_map[key] = quant_map.get(key, 0.0) + q.quantity

        row = 1
        for product in product_data:
            # Last Ordered Date
            so_date = so_dates.get(product.id)
            if so_date:
                sheet.write(row, 0, so_date.strftime('%d/%m/%Y'))
            else:
                sheet.write(row, 0, '')

            # Last Received Date
            po_date = po_dates.get(product.id)
            if po_date:
                sheet.write(row, 1, po_date.strftime('%d/%m/%Y'))
            else:
                sheet.write(row, 1, '')

            sheet.write(row, 2, product.categ_id.name or '')

            # Split vendor details
            vendor_names = []
            vendor_qtys = []
            vendor_uoms = []
            vendor_prices = []
            for seller in product.seller_ids:
                vendor_names.append(seller.partner_id.name or '')
                vendor_qtys.append(str(seller.min_qty or 0.0))
                uom = _get_seller_uom(seller)
                vendor_uoms.append(uom.name if uom else '')
                vendor_prices.append(str(seller.price or 0.0))

            sheet.write(row, 3, ", ".join(vendor_names))
            sheet.write(row, 4, ", ".join(vendor_qtys))
            sheet.write(row, 5, ", ".join(vendor_uoms))
            sheet.write(row, 6, ", ".join(vendor_prices))

            sheet.write(row, 7, product.barcode or '')
            sheet.write(row, 8, product.name or '')
            sheet.write(row, 9, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 10, product.status_topaz or '')
            else:
                sheet.write(row, 10, '')

            sheet.write(row, 11, product.uom_id.display_name or '')
            sheet.write(row, 12, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 13, tax_name)
            sheet.write(row, 14, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = quant_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class POReturnsWithoutCreditNoteXlsx(models.AbstractModel):
    _name = 'report.po_returns_without_credit_note_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        self.env.cr.execute("""
            SELECT
                po.id AS po_id,
                po.name AS po_name,
                po.partner_id,
                po.company_id,
                sm.picking_id AS return_picking_id,
                sm.product_id,
                sm.product_uom_qty,
                sm.product_uom,
                sp.name AS return_picking_name,
                COALESCE(sp.date_done, sm.date) AS return_date
            FROM stock_move sm
            INNER JOIN stock_move orig_sm ON sm.origin_returned_move_id = orig_sm.id
            INNER JOIN purchase_order_line pol ON orig_sm.purchase_line_id = pol.id
            INNER JOIN purchase_order po ON pol.order_id = po.id
            LEFT JOIN stock_picking sp ON sm.picking_id = sp.id
            WHERE sm.state = 'done'
              AND sm.origin_returned_move_id IS NOT NULL
            ORDER BY po.id, COALESCE(sp.date_done, sm.date)
        """)
        rows = self.env.cr.dictfetchall()

        header_format = workbook.add_format({
            'align': 'left', 'valign': 'vcenter', 'bold': 1,
            'border': 2, 'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('PO Returns Without Credit Note')
        sheet.set_column('A:A', 18)
        sheet.set_column('B:B', 25)
        sheet.set_column('C:C', 20)
        sheet.set_column('D:D', 22)
        sheet.set_column('E:E', 14)
        sheet.set_column('F:F', 40)
        sheet.set_column('G:G', 16)
        sheet.set_column('H:H', 10)
        sheet.set_column('I:I', 22)

        headers = [
            'PO Number', 'Vendor', 'Company', 'Return Picking Number',
            'Return Date', 'Product', 'Returned Quantity', 'UoM',
            'Credit Note Status',
        ]
        for col, header in enumerate(headers):
            sheet.write(0, col, header, header_format)

        if not rows:
            return

        po_ids = list({r['po_id'] for r in rows})

        po_ids_with_credit_notes = set()
        if po_ids:
            self.env.cr.execute("""
                SELECT DISTINCT pol.order_id
                FROM account_move_line aml
                JOIN account_move am ON aml.move_id = am.id
                JOIN purchase_order_line pol ON aml.purchase_line_id = pol.id
                WHERE am.move_type = 'in_refund'
                  AND am.state NOT IN ('cancel')
                  AND pol.order_id IN %s
            """, [tuple(po_ids)])
            po_ids_with_credit_notes = {r[0] for r in self.env.cr.fetchall()}

        pickings = {p.id: p for p in self.env['stock.picking'].browse(
            list({r['return_picking_id'] for r in rows})
        )}
        products = {p.id: p for p in self.env['product.product'].browse(
            list({r['product_id'] for r in rows})
        )}
        partners = {p.id: p for p in self.env['res.partner'].browse(
            list({r['partner_id'] for r in rows})
        )}
        companies = {c.id: c for c in self.env['res.company'].browse(
            list({r['company_id'] for r in rows})
        )}
        uoms = {u.id: u for u in self.env['uom.uom'].browse(
            list({r['product_uom'] for r in rows if r['product_uom']})
        )}

        row_idx = 1
        for row in rows:
            if row['po_id'] in po_ids_with_credit_notes:
                continue
            picking = pickings.get(row['return_picking_id'])
            product = products.get(row['product_id'])
            partner = partners.get(row['partner_id'])
            company = companies.get(row['company_id'])
            uom = uoms.get(row['product_uom'])

            sheet.write(row_idx, 0, row['po_name'])
            sheet.write(row_idx, 1, partner.name if partner else '')
            sheet.write(row_idx, 2, company.name if company else '')
            sheet.write(row_idx, 3, row['return_picking_name'] or (picking.name if picking else ''))
            if row['return_date']:
                if hasattr(row['return_date'], 'strftime'):
                    sheet.write(row_idx, 4, row['return_date'].strftime('%d/%m/%Y'))
                else:
                    sheet.write(row_idx, 4, str(row['return_date']))
            else:
                sheet.write(row_idx, 4, '')
            sheet.write(row_idx, 5, product.display_name if product else '')
            sheet.write(row_idx, 6, row['product_uom_qty'])
            sheet.write(row_idx, 7, uom.name if uom else '')
            sheet.write(row_idx, 8, 'Missing Credit Note')
            row_idx += 1


class ReceivedPOWOVendorBillXlsx(models.AbstractModel):
    _name = 'report.received_po_without_vendor_bill_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        self.env.cr.execute("""
            SELECT DISTINCT
                po.id AS po_id,
                po.name AS po_name,
                po.partner_id,
                po.company_id,
                po.amount_total,
                po.currency_id,
                sp.id AS receipt_picking_id,
                sp.name AS receipt_name,
                sp.date_done AS receipt_date
            FROM stock_move sm
            INNER JOIN purchase_order_line pol ON sm.purchase_line_id = pol.id
            INNER JOIN purchase_order po ON pol.order_id = po.id
            INNER JOIN stock_picking sp ON sm.picking_id = sp.id
            INNER JOIN stock_picking_type spt ON sp.picking_type_id = spt.id
            WHERE spt.code = 'incoming'
              AND sm.state = 'done'
              AND sp.state = 'done'
              AND sm.purchase_line_id IS NOT NULL
            ORDER BY po.id, sp.date_done
        """)
        rows = self.env.cr.dictfetchall()

        header_format = workbook.add_format({
            'align': 'left', 'valign': 'vcenter', 'bold': 1,
            'border': 2, 'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('Received PO Without Vendor Bill')
        sheet.set_column('A:A', 18)
        sheet.set_column('B:B', 25)
        sheet.set_column('C:C', 20)
        sheet.set_column('D:D', 22)
        sheet.set_column('E:E', 14)
        sheet.set_column('F:F', 16)
        sheet.set_column('G:G', 10)
        sheet.set_column('H:H', 18)

        headers = [
            'PO Number', 'Vendor', 'Company', 'Receipt Number',
            'Receipt Date', 'Total Amount', 'Currency', 'Invoice Status',
        ]
        for col, header in enumerate(headers):
            sheet.write(0, col, header, header_format)

        if not rows:
            return

        po_ids = list({r['po_id'] for r in rows})

        po_ids_with_bills = set()
        if po_ids:
            self.env.cr.execute("""
                SELECT DISTINCT pol.order_id
                FROM account_move_line aml
                JOIN account_move am ON aml.move_id = am.id
                JOIN purchase_order_line pol ON aml.purchase_line_id = pol.id
                WHERE am.move_type = 'in_invoice'
                  AND am.state NOT IN ('cancel')
                  AND pol.order_id IN %s
            """, [tuple(po_ids)])
            po_ids_with_bills = {r[0] for r in self.env.cr.fetchall()}

        partners = {p.id: p for p in self.env['res.partner'].browse(
            list({r['partner_id'] for r in rows})
        )}
        companies = {c.id: c for c in self.env['res.company'].browse(
            list({r['company_id'] for r in rows})
        )}
        currencies = {c.id: c for c in self.env['res.currency'].browse(
            list({r['currency_id'] for r in rows if r['currency_id']})
        )}

        row_idx = 1
        for row in rows:
            if row['po_id'] in po_ids_with_bills:
                continue
            partner = partners.get(row['partner_id'])
            company = companies.get(row['company_id'])
            currency = currencies.get(row['currency_id'])

            sheet.write(row_idx, 0, row['po_name'])
            sheet.write(row_idx, 1, partner.name if partner else '')
            sheet.write(row_idx, 2, company.name if company else '')
            sheet.write(row_idx, 3, row['receipt_name'])
            if row['receipt_date']:
                if hasattr(row['receipt_date'], 'strftime'):
                    sheet.write(row_idx, 4, row['receipt_date'].strftime('%d/%m/%Y'))
                else:
                    sheet.write(row_idx, 4, str(row['receipt_date']))
            else:
                sheet.write(row_idx, 4, '')
            sheet.write(row_idx, 5, row['amount_total'])
            sheet.write(row_idx, 6, currency.name if currency else '')
            sheet.write(row_idx, 7, 'No Vendor Bill')
            row_idx += 1


class AllSalesProductMovesReportXlsx(models.AbstractModel):
    _name = 'report.sales_order_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        product_obj = self.env['product.product']
        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search(domain=[])
        stock_location_data = _filter_branch_locations(stock_location_obj.search(
            domain=[('usage', '=', 'internal')]))

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Vendor Min Qty", left_format)
        sheet.write("D1", "Vendor UOM", left_format)
        sheet.write("E1", "Vendor Price", left_format)
        sheet.write("F1", "Barcode", left_format)
        sheet.write("G1", "Product Name", left_format)
        sheet.write("H1", "Internal Reference", left_format)
        sheet.write("I1", "Status", left_format)
        sheet.write("J1", "UOM", left_format)
        sheet.write("K1", "Cost price", left_format)
        sheet.write("L1", "VAT", left_format)
        sheet.write("M1", "Selling price", left_format)

        stock_columns = 13
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name + "  Sold Qty", left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        # Query optimization: pre-fetch sales orders and pickings
        sale_stock_map = {}
        if product_data:
            sales_orders = self.env['sale.order'].search([
                ('date_order', '>=', date_from),
                ('date_order', '<=', date_to),
                ('state', '=', 'sale')
            ])
            pickings = sales_orders.mapped('picking_ids')
            if pickings:
                move_lines = self.env['stock.move.line'].search([
                    ('picking_id', 'in', pickings.ids),
                    ('product_id', 'in', product_data.ids)
                ])
                for line in move_lines:
                    # A sale/delivery moves stock OUT of the branch and INTO
                    # the customer location, so the branch is location_id
                    # (source), not location_dest_id (destination = customer).
                    loc = line.picking_id.location_id.name
                    key = (line.product_id.id, loc)
                    sale_stock_map[key] = sale_stock_map.get(key, 0.0) + line.qty_done

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')

            # Split vendor details
            vendor_names = []
            vendor_qtys = []
            vendor_uoms = []
            vendor_prices = []
            for seller in product.seller_ids:
                vendor_names.append(seller.partner_id.name or '')
                vendor_qtys.append(str(seller.min_qty or 0.0))
                uom = _get_seller_uom(seller)
                vendor_uoms.append(uom.name if uom else '')
                vendor_prices.append(str(seller.price or 0.0))

            sheet.write(row, 1, ", ".join(vendor_names))
            sheet.write(row, 2, ", ".join(vendor_qtys))
            sheet.write(row, 3, ", ".join(vendor_uoms))
            sheet.write(row, 4, ", ".join(vendor_prices))

            sheet.write(row, 5, product.barcode or '')
            sheet.write(row, 6, product.name or '')
            sheet.write(row, 7, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 8, product.status_topaz or '')
            else:
                sheet.write(row, 8, '')

            sheet.write(row, 9, product.uom_id.display_name or '')
            sheet.write(row, 10, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 11, tax_name)
            sheet.write(row, 12, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = sale_stock_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class AllPurchaseProductMovesReportXlsx(models.AbstractModel):
    _name = 'report.purchase_order_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        product_obj = self.env['product.product']
        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search(domain=[])
        stock_location_data = stock_location_obj.search(
            domain=[
                ('usage', '=', 'internal'),
                '|',
                ('complete_name', 'ilike', 'fc/stock'),
                ('complete_name', 'ilike', 'DC/DC-WEST-GCC'),
            ])

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Vendor Min Qty", left_format)
        sheet.write("D1", "Vendor UOM", left_format)
        sheet.write("E1", "Vendor Price", left_format)
        sheet.write("F1", "Barcode", left_format)
        sheet.write("G1", "Product Name", left_format)
        sheet.write("H1", "Internal Reference", left_format)
        sheet.write("I1", "Status", left_format)
        sheet.write("J1", "UOM", left_format)
        sheet.write("K1", "Cost price", left_format)
        sheet.write("L1", "VAT", left_format)
        sheet.write("M1", "Selling price", left_format)

        stock_columns = 13
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.complete_name + "  Received QTY", left_format)
            stock_list[stock.complete_name] = stock_columns
            stock_columns += 1

        # Query optimization: pre-fetch purchase orders and pickings
        purchase_stock_map = {}
        if product_data:
            purchase_orders = self.env['purchase.order'].search([
                ('date_order', '>=', date_from),
                ('date_order', '<=', date_to),
                ('state', '=', 'purchase')
            ])
            pickings = purchase_orders.mapped('picking_ids')
            if pickings:
                move_lines = self.env['stock.move.line'].search([
                    ('picking_id', 'in', pickings.ids),
                    ('product_id', 'in', product_data.ids)
                ])
                for line in move_lines:
                    loc = line.picking_id.location_dest_id.complete_name
                    key = (line.product_id.id, loc)
                    purchase_stock_map[key] = purchase_stock_map.get(key, 0.0) + line.qty_done

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')

            # Split vendor details
            vendor_names = []
            vendor_qtys = []
            vendor_uoms = []
            vendor_prices = []
            for seller in product.seller_ids:
                vendor_names.append(seller.partner_id.name or '')
                vendor_qtys.append(str(seller.min_qty or 0.0))
                uom = _get_seller_uom(seller)
                vendor_uoms.append(uom.name if uom else '')
                vendor_prices.append(str(seller.price or 0.0))

            sheet.write(row, 1, ", ".join(vendor_names))
            sheet.write(row, 2, ", ".join(vendor_qtys))
            sheet.write(row, 3, ", ".join(vendor_uoms))
            sheet.write(row, 4, ", ".join(vendor_prices))

            sheet.write(row, 5, product.barcode or '')
            sheet.write(row, 6, product.name or '')
            sheet.write(row, 7, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 8, product.status_topaz or '')
            else:
                sheet.write(row, 8, '')

            sheet.write(row, 9, product.uom_id.display_name or '')
            sheet.write(row, 10, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 11, tax_name)
            sheet.write(row, 12, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = purchase_stock_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class ReturnReportXlsx(models.AbstractModel):
    """Return Report - same layout as the Sales Report, but the branch
    columns are the '-RETURN' locations themselves, showing quantity that
    moved INTO each return location during the selected period.
    """
    _name = 'report.return_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        product_obj = self.env['product.product']
        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search(domain=[])
        stock_location_data = _filter_return_locations(stock_location_obj.search(
            domain=[('usage', '=', 'internal')]))

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Barcode", left_format)
        sheet.write("D1", "Product Name", left_format)
        sheet.write("E1", "Internal Reference", left_format)
        sheet.write("F1", "Status", left_format)
        sheet.write("G1", "UOM", left_format)
        sheet.write("H1", "Cost price", left_format)
        sheet.write("I1", "VAT", left_format)
        sheet.write("J1", "Selling price", left_format)

        stock_columns = 10
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name + "  Returned Qty", left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        # A return moves stock FROM the customer INTO the branch's return
        # location. First find return pickings (name contains "RTN"), then get
        # their stock moves. The actual destination is the main branch location
        # (e.g. "NCFC"), not the "-RETURN" sub-location, so we map each
        # destination to the matching -RETURN column by name prefix.
        return_stock_map = {}
        if product_data and stock_location_data:
            pickings = self.env['stock.picking'].search([
                ('name', 'ilike', 'RTN'),
                ('state', '=', 'done'),
            ])
            if pickings:
                moves = self.env['stock.move'].search([
                    ('picking_id', 'in', pickings.ids),
                    ('product_id', 'in', product_data.ids),
                    ('state', '=', 'done'),
                    ('date', '>=', date_from),
                    ('date', '<=', date_to),
                ])
                qty_field = 'quantity' if 'quantity' in self.env['stock.move']._fields else 'product_uom_qty'
                for move in moves:
                    branch_name = move.location_dest_id.name
                    # Find the -RETURN column whose name starts with this branch
                    for ret_name in stock_list:
                        if ret_name.startswith(branch_name):
                            key = (move.product_id.id, ret_name)
                            return_stock_map[key] = return_stock_map.get(key, 0.0) + move[qty_field]
                            break

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')
            sheet.write(row, 1, ", ".join(
                s.partner_id.name or '' for s in product.seller_ids))
            sheet.write(row, 2, product.barcode or '')
            sheet.write(row, 3, product.name or '')
            sheet.write(row, 4, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 5, product.status_topaz or '')
            else:
                sheet.write(row, 5, '')

            sheet.write(row, 6, product.uom_id.display_name or '')
            sheet.write(row, 7, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 8, tax_name)
            sheet.write(row, 9, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = return_stock_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class ExpiryReportXlsx(models.AbstractModel):
    """Expiry Report - same layout as the Sales Report, with branch columns
    showing quantity whose lot expiration_date or removal_date falls within
    the selected period.
    """
    _name = 'report.expiry_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        stock_quant_obj = self.env['stock.quant']
        product_obj = self.env['product.product']
        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search(domain=[])
        stock_location_data = _filter_branch_locations(stock_location_obj.search(
            domain=[('usage', '=', 'internal')]))

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Barcode", left_format)
        sheet.write("D1", "Product Name", left_format)
        sheet.write("E1", "Internal Reference", left_format)
        sheet.write("F1", "Status", left_format)
        sheet.write("G1", "UOM", left_format)
        sheet.write("H1", "Cost price", left_format)
        sheet.write("I1", "VAT", left_format)
        sheet.write("J1", "Selling price", left_format)

        stock_columns = 10
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name + "  Expiry Qty", left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        expiry_map = {}
        if product_data and stock_location_data:
            lot_obj = self.env['stock.lot']
            has_expiry = 'expiration_date' in lot_obj._fields and 'removal_date' in lot_obj._fields
            domain = [
                ('product_id', 'in', product_data.ids),
                ('location_id', 'in', stock_location_data.ids),
                ('quantity', '>', 0),
            ]
            if has_expiry:
                domain += [
                    '|',
                    '&', ('lot_id.expiration_date', '>=', date_from),
                         ('lot_id.expiration_date', '<=', date_to),
                    '&', ('lot_id.removal_date', '>=', date_from),
                         ('lot_id.removal_date', '<=', date_to),
                ]
            quants = stock_quant_obj.search(domain)
            for q in quants:
                key = (q.product_id.id, q.location_id.name)
                expiry_map[key] = expiry_map.get(key, 0.0) + q.quantity

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')
            sheet.write(row, 1, ", ".join(
                s.partner_id.name or '' for s in product.seller_ids))
            sheet.write(row, 2, product.barcode or '')
            sheet.write(row, 3, product.name or '')
            sheet.write(row, 4, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 5, product.status_topaz or '')
            else:
                sheet.write(row, 5, '')

            sheet.write(row, 6, product.uom_id.display_name or '')
            sheet.write(row, 7, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 8, tax_name)
            sheet.write(row, 9, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = expiry_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class ScrapReportXlsx(models.AbstractModel):
    """Scrap Report - same layout as the Sales Report, with branch columns
    showing scrapped quantity during the selected period.

    Uses Odoo's standard stock.scrap model: product_id, scrap_location_id
    (destination, usage='inventory'), scrap_qty, date_done, state.
    """
    _name = 'report.scrap_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        stock_scrap_obj = self.env['stock.scrap']
        product_obj = self.env['product.product']
        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search(domain=[])
        # Confirmed from the stock.scrap form's field inspector: scrap
        # destinations use usage='inventory', and the field on stock.scrap
        # is 'scrap_location_id' - NOT 'location_id' (that's the source).
        stock_location_data = stock_location_obj.search(
            domain=[('usage', '=', 'inventory')])

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Barcode", left_format)
        sheet.write("D1", "Product Name", left_format)
        sheet.write("E1", "Internal Reference", left_format)
        sheet.write("F1", "Status", left_format)
        sheet.write("G1", "UOM", left_format)
        sheet.write("H1", "Cost price", left_format)
        sheet.write("I1", "VAT", left_format)
        sheet.write("J1", "Selling price", left_format)

        stock_columns = 10
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name + "  Scrapped Qty", left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        scrap_map = {}
        if product_data and stock_location_data:
            scraps = stock_scrap_obj.search([
                ('product_id', 'in', product_data.ids),
                ('scrap_location_id', 'in', stock_location_data.ids),
                ('date_done', '>=', date_from),
                ('date_done', '<=', date_to),
                ('state', '=', 'done'),
            ])
            for s in scraps:
                key = (s.product_id.id, s.scrap_location_id.name)
                scrap_map[key] = scrap_map.get(key, 0.0) + s.scrap_qty

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')
            sheet.write(row, 1, ", ".join(
                s.partner_id.name or '' for s in product.seller_ids))
            sheet.write(row, 2, product.barcode or '')
            sheet.write(row, 3, product.name or '')
            sheet.write(row, 4, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 5, product.status_topaz or '')
            else:
                sheet.write(row, 5, '')

            sheet.write(row, 6, product.uom_id.display_name or '')
            sheet.write(row, 7, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 8, tax_name)
            sheet.write(row, 9, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = scrap_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1


class TvScrapReportXlsx(models.AbstractModel):
    """Scrap Report filtered for TV Transit Locations"""
    _name = 'report.tv_transit_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        stock_location_obj = self.env['stock.location']
        stock_scrap_obj = self.env['stock.scrap']
        product_obj = self.env['product.product']

        date_from = fields.Datetime.from_string(data['form']['date_from'])
        date_to = fields.Datetime.from_string(data['form']['date_to'])
        date_to = date_to + timedelta(hours=23, minutes=59, seconds=59)

        product_data = product_obj.search([])

        # --- TV TRANSIT LOCATION FILTER ---
        stock_location_data = stock_location_obj.search([
            ('name', 'ilike', 'tv-'),
            ('name', 'not ilike', 'old')
            # ('usage', '=', 'transit')
        ])

        left_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'bold': 1,
            'border': 2,
            'bg_color': 'gray',
        })

        sheet = workbook.add_worksheet('sheet' + '/' + str(1))
        sheet.set_column('A:A', 25)
        sheet.set_column('B:M', 20)

        sheet.write("A1", "Category", left_format)
        sheet.write("B1", "Vendor Name", left_format)
        sheet.write("C1", "Barcode", left_format)
        sheet.write("D1", "Product Name", left_format)
        sheet.write("E1", "Internal Reference", left_format)
        sheet.write("F1", "Status", left_format)
        sheet.write("G1", "UOM", left_format)
        sheet.write("H1", "Cost price", left_format)
        sheet.write("I1", "VAT", left_format)
        sheet.write("J1", "Selling price", left_format)

        stock_columns = 10
        stock_list = {}
        for stock in stock_location_data:
            sheet.write(0, stock_columns, stock.name + "  Transient Qty", left_format)
            stock_list[stock.name] = stock_columns
            stock_columns += 1

        scrap_map = {}
        if product_data and stock_location_data:
            scraps = stock_scrap_obj.search([
                ('product_id', 'in', product_data.ids),
                # Using location_id (source) because items are usually scrapped FROM transit, not TO it.
                ('location_id', 'in', stock_location_data.ids),
                ('date_done', '>=', date_from),
                ('date_done', '<=', date_to),
                ('state', '=', 'done'),
            ])
            for s in scraps:
                # Group by the source location name
                key = (s.product_id.id, s.location_id.name)
                scrap_map[key] = scrap_map.get(key, 0.0) + s.scrap_qty

        row = 1
        for product in product_data:
            sheet.write(row, 0, product.categ_id.name or '')
            sheet.write(row, 1, ", ".join(
                s.partner_id.name or '' for s in product.seller_ids))
            sheet.write(row, 2, product.barcode or '')
            sheet.write(row, 3, product.name or '')
            sheet.write(row, 4, product.default_code or '')

            if 'status_topaz' in product._fields:
                sheet.write(row, 5, product.status_topaz or '')
            else:
                sheet.write(row, 5, '')

            sheet.write(row, 6, product.uom_id.display_name or '')
            sheet.write(row, 7, product.product_tmpl_id.standard_price or 0.0)

            tax_name = ""
            for tax in product.taxes_id:
                if tax_name:
                    tax_name = tax_name + "," + tax.display_name
                else:
                    tax_name = tax.display_name
            sheet.write(row, 8, tax_name)
            sheet.write(row, 9, product.lst_price or 0.0)

            for stock_name, col_idx in stock_list.items():
                qty = scrap_map.get((product.id, stock_name), 0.0)
                if qty:
                    sheet.write(row, col_idx, qty)

            row += 1










