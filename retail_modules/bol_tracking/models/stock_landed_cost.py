# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StockLandedCost(models.Model):
    _inherit = 'stock.landed.cost'

    purchase_id = fields.Many2one(
        comodel_name='purchase.order',
        string='Purchase Order',
        copy=False,
        tracking=True,
        index=True,
    )

    def _sync_bol_from_bill(self):
        """Fill BOL on cost lines using vendor bill → PO line direct link."""
        for lc in self:
            if not lc.vendor_bill_id:
                continue
            if not lc.purchase_id:
                pos = lc.vendor_bill_id.invoice_line_ids.mapped(
                    'purchase_line_id.order_id'
                )
                if len(pos) == 1:
                    lc.purchase_id = pos[0]
            product_bol_map = {}
            for bill_line in lc.vendor_bill_id.invoice_line_ids:
                po_line = bill_line.purchase_line_id
                if po_line and po_line.bill_of_lading and bill_line.product_id:
                    product_bol_map[bill_line.product_id.id] = po_line.bill_of_lading
            for line in lc.cost_lines:
                if line.product_id and line.product_id.id in product_bol_map:
                    line.bill_of_lading = product_bol_map[line.product_id.id]

    def _stamp_bol_on_move_lines(self):
        """Stamp BOL from cost lines onto all journal lines via SQL."""
        for lc in self:
            if not lc.account_move_id:
                continue

            lc.account_move_id.sudo().landed_cost_id = lc.id

            bol = next(
                (line.bill_of_lading for line in lc.cost_lines if line.bill_of_lading),
                None
            )
            if not bol:
                continue

            # Use SQL directly to bypass Odoo's posted move lock
            self.env.cr.execute("""
                UPDATE account_move_line
                SET bill_of_lading = %s
                WHERE move_id = %s
            """, [bol, lc.account_move_id.id])

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._sync_bol_from_bill()
        return records

    @api.onchange('vendor_bill_id')
    def _onchange_vendor_bill_id_set_po(self):
        self._sync_bol_from_bill()

    @api.onchange('purchase_id')
    def _onchange_purchase_id_bol(self):
        if not self.purchase_id:
            return
        for line in self.cost_lines:
            if not line.product_id:
                continue
            po_line = self.purchase_id.order_line.filtered(
                lambda l: l.product_id == line.product_id
            )
            if po_line:
                line.bill_of_lading = po_line[0].bill_of_lading

    def button_validate(self):
        self._sync_bol_from_bill()
        res = super().button_validate()
        self._stamp_bol_on_move_lines()
        return res