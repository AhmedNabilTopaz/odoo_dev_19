from odoo import api, fields, models

class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    hroof_tax_amount = fields.Monetary(
        string='HROOF Tax Amount',
        compute='_compute_hroof_tax_amount',
        currency_field='currency_id',
        help="Tax amount calculated for HROOF report (price_total - price_subtotal)"
    )

    @api.depends('price_total', 'price_subtotal')
    def _compute_hroof_tax_amount(self):
        for line in self:
            line.hroof_tax_amount = line.price_total - line.price_subtotal