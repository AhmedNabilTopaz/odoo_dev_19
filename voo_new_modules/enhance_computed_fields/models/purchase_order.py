from odoo import api, fields, models


class SubTotalReceived(models.Model):
    _inherit = "purchase.order"

    amount_received_total = fields.Monetary(
        string="Total Received (Incl. Taxes)",
        compute="_compute_amount_received_total",
        store=True,
        currency_field="currency_id",
    )

    amount_received_tax = fields.Monetary(
        string="Taxes Received",
        compute="_compute_amount_received_total",
        store=True,
        currency_field="currency_id",
    )

    amount_received_untaxed = fields.Monetary(
        string="Untaxed Received",
        compute="_compute_amount_received_total",
        store=True,
        currency_field="currency_id",
    )

    @api.depends(
        'order_line.sub_total_received',
        'order_line.price_tax_received',
        'order_line.price_total_received',
    )
    def _compute_amount_received_total(self):
        for order in self:
            lines = order.order_line.filtered(lambda l: not l.display_type)
            order.amount_received_untaxed = sum(lines.mapped('sub_total_received'))
            order.amount_received_tax = sum(lines.mapped('price_tax_received'))
            order.amount_received_total = sum(lines.mapped('price_total_received'))
