from odoo import models


class PurchaseOrderXlsx(models.AbstractModel):
    _name = 'report.topaz_voo_editing.purchase_order_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def _get_uom_field(self):
        for fname in ('product_uom_id', 'product_uom', 'uom_id'):
            if fname in self.env['purchase.order.line']._fields:
                return fname
        return 'product_uom'

    def generate_xlsx_report(self, workbook, data, objects):
        sheet = workbook.add_worksheet('Purchase Order')
        bold = workbook.add_format({'bold': True, 'font_size': 12})
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#D9E1F2',
            'border': 1,
            'font_size': 10,
        })
        cell_format = workbook.add_format({
            'border': 1,
            'font_size': 10,
        })
        date_format = workbook.add_format({
            'border': 1,
            'font_size': 10,
            'num_format': 'yyyy-mm-dd',
        })
        amount_format = workbook.add_format({
            'border': 1,
            'font_size': 10,
            'num_format': '#,##0.00',
        })

        uom_field = self._get_uom_field()

        sheet.set_column('A:A', 18)
        sheet.set_column('B:B', 18)
        sheet.set_column('C:C', 8)
        sheet.set_column('D:D', 12)
        sheet.set_column('E:E', 14)
        sheet.set_column('F:F', 14)
        sheet.set_column('G:G', 12)
        sheet.set_column('H:H', 12)

        for obj in objects:
            sheet.merge_range('A1:H1', f'Purchase Order: {obj.name}', bold)
            row = 2
            sheet.write(row, 0, 'Vendor:', bold)
            sheet.write(row, 1, obj.partner_id.name or '')
            row += 1
            sheet.write(row, 0, 'Order Date:', bold)
            sheet.write(row, 1, obj.date_order, date_format)
            row += 1
            sheet.write(row, 0, 'Status:', bold)
            sheet.write(row, 1, dict(obj._fields['state'].selection).get(obj.state, ''))
            row += 1
            sheet.write(row, 0, 'Currency:', bold)
            sheet.write(row, 1, obj.currency_id.name or '')
            row += 1

            row += 1
            headers = ['Product', 'Description', 'Quantity', 'UOM', 'Unit Price', 'Discount %', 'Taxes', 'Total']
            for col, header in enumerate(headers):
                sheet.write(row, col, header, header_format)

            row += 1
            for line in obj.order_line:
                if line.display_type:
                    continue
                sheet.write(row, 0, line.product_id.display_name or '', cell_format)
                sheet.write(row, 1, line.name or '', cell_format)
                sheet.write(row, 2, line.product_qty, cell_format)
                uom = line[uom_field]
                sheet.write(row, 3, uom.display_name if uom else '', cell_format)
                sheet.write(row, 4, line.price_unit, amount_format)
                sheet.write(row, 5, line.discount or 0.0, cell_format)
                sheet.write(row, 6, ', '.join(line.tax_ids.mapped('name')) if line.tax_ids else '', cell_format)
                sheet.write(row, 7, line.price_subtotal, amount_format)
                row += 1

            row += 1
            sheet.write(row, 0, 'Untaxed Total:', bold)
            sheet.write(row, 7, obj.amount_untaxed, amount_format)
            row += 1
            sheet.write(row, 0, 'Tax Total:', bold)
            sheet.write(row, 7, obj.amount_tax, amount_format)
            row += 1
            sheet.write(row, 0, 'Total:', bold)
            sheet.write(row, 7, obj.amount_total, amount_format)
