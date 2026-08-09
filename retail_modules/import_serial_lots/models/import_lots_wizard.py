import base64
import tempfile
import openpyxl
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class ImportLotWizard(models.TransientModel):
    _name = 'import.lot.wizard'
    _description = 'Import Lots from Excel'

    move_id = fields.Many2one('stock.move', string='Stock Move', required=True)
    file = fields.Binary(string='Excel File', required=True)
    file_name = fields.Char(string='Filename')

    def action_import(self):
        picking_id = self.move_id.picking_id

        file_data = base64.b64decode(self.file)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
            tmp.write(file_data)
            tmp.seek(0)
            wb = openpyxl.load_workbook(tmp.name)
            sheet = wb.active
            seen_lots = set()

            for row_idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
                # Skip fully blank rows (common trailing rows in xlsx files)
                if row is None or all(cell in (None, '') for cell in row):
                    continue

                location_name = row[0] if len(row) > 0 else None
                lot_name = row[1] if len(row) > 1 else None
                qty_raw = row[2] if len(row) > 2 else None

                if location_name in (None, ''):
                    raise UserError(_('Missing Location on row %d.') % row_idx)
                if lot_name in (None, ''):
                    raise UserError(_('Missing Lot/Serial on row %d.') % row_idx)
                if qty_raw in (None, ''):
                    raise UserError(_('Missing Quantity on row %d.') % row_idx)

                try:
                    qty = float(qty_raw)
                except (ValueError, TypeError):
                    raise UserError(_('Invalid Quantity "%s" on row %d.') % (qty_raw, row_idx))

                if qty <= 0:
                    raise UserError(_('Quantity must be greater than zero on row %d.') % row_idx)

                if lot_name in seen_lots:
                    raise UserError(
                        _('Duplicate Lot/Serial "%s" found on row %d. Each lot must be unique.') % (lot_name, row_idx))

                seen_lots.add(lot_name)

                if '/' in str(location_name):
                    location_name = str(location_name).split('/', 1)[1].strip()
                location = self.env['stock.location'].search([('name', '=', location_name)], limit=1)
                if not location:
                    raise UserError(_('Location "%s" not found.') % location_name)

                lot = self.env['stock.lot'].search([('name', '=', lot_name)], limit=1)
                if not lot:
                    lot = self.env['stock.lot'].create({
                        'name': lot_name,
                        'product_id': self.move_id.product_id.id
                    })

                self.env['stock.move.line'].create({
                    'picking_id': picking_id.id,
                    'location_id': location.id,
                    'location_dest_id': picking_id.location_dest_id.id,
                    'product_id': self.move_id.product_id.id,
                    'lot_id': lot.id,
                    'quantity': qty,
                    'lot_name': lot.name,
                    'product_uom_id': self.move_id.product_uom.id,
                })