# -*- coding: utf-8 -*-
from odoo import api, fields, models,_
from odoo.exceptions import UserError


class StockLandedCostLines(models.Model):
    _inherit = 'stock.landed.cost.lines'

    bill_of_lading = fields.Char(
        string='Bill of Lading',
        store=True,
        readonly=False,
        help='Auto-filled from the matching Purchase Order line (same product).',
    )

    @api.onchange('product_id')
    def _onchange_product_id_bol(self):
        self._compute_bol_from_po()

    def _compute_bol_from_po(self):
        for line in self:
            po = line.cost_id.purchase_id
            if not po or not line.product_id:
                continue
            po_line = po.order_line.filtered(
                lambda l: l.product_id == line.product_id
            )
            if po_line:
                line.bill_of_lading = po_line[0].bill_of_lading

    def action_open_bol_suggestion(self):
        self.ensure_one()
        if not self.bill_of_lading:
            raise UserError(_("Please enter a Bill of Lading first."))

        account = self.env['bol.cost.suggestion.wizard']._get_account_from_product(
            self.product_id, self.env.company
        )

        wizard = self.env['bol.cost.suggestion.wizard'].create({
            'landed_cost_line_id': self.id,
            'bol_value': self.bill_of_lading,
            'account_id': account.id if account else False,
            'current_cost': self.price_unit,  # or cost depending on your field name
        })
        # Auto-populate lines immediately if account found
        if account:
            wizard.action_refresh()

        return {
            'type': 'ir.actions.act_window',
            'name': _('Suggested Cost from BOL'),
            'res_model': 'bol.cost.suggestion.wizard',
            'res_id': wizard.id,
            'view_mode': 'form',
            'target': 'new',
        }

class StockValuationAdjustmentLines(models.Model):
    _inherit = 'stock.valuation.adjustment.lines'

    bill_of_lading = fields.Char(
        string='Bill of Lading',
        store=True,
        readonly=True,
        help='Auto-filled from the matching Landed Cost line.',
    )