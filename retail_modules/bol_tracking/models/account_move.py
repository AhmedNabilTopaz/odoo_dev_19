# -*- coding: utf-8 -*-
from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    landed_cost_id = fields.Many2one(
        comodel_name='stock.landed.cost',
        string='Landed Cost',
        copy=False,
        index=True,
        ondelete='set null',
    )

    def action_post(self):
        res = super().action_post()

        for move in self:
            if move.move_type != 'in_invoice':
                continue

            for line in move.invoice_line_ids:
                po_line = line.purchase_line_id

                if not po_line or not po_line.bill_of_lading:
                    continue

                line.bill_of_lading = po_line.bill_of_lading

        return res