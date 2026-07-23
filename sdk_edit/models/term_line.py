from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SaleOrderTermLine(models.Model):
    _name = "sale.order.term.line"
    _description = "Sale Order Terms & Conditions Line"
    _order = "id"  # removed sequence

    # =====================
    # RELATIONS
    # =====================
    sale_order_id = fields.Many2one(
        "sale.order",
        string="Sale Order",
        required=True,
        ondelete="cascade"
    )

    currency_id = fields.Many2one(
        related="sale_order_id.currency_id",
        store=True,
        readonly=True
    )

    # =====================
    # FIELDS
    # =====================
    description = fields.Html(
        string="Coverage",
        required=True
    )

    percentage = fields.Float(
        string="Percentage (%)",
        required=True
    )

    amount = fields.Monetary(
        string="Amount",
        compute="_compute_amount",
        store=True
    )

    # =====================
    # COMPUTE
    # =====================
    @api.depends("percentage", "sale_order_id.amount_total")
    def _compute_amount(self):
        for line in self:
            order_total = line.sale_order_id.amount_total or 0.0
            line.amount = order_total * (line.percentage / 100.0)

    # =====================
    # VALIDATION: LOCK AFTER CONFIRM
    # =====================
    def write(self, vals):
        # for line in self:
        #     if line.sale_order_id.state not in ("draft", "sent"):
        #         raise ValidationError(
        #             "You cannot modify Terms & Conditions after the quotation is confirmed."
        #         )
        res = super().write(vals)
        self._validate_total_percentage()
        return res

    def unlink(self):
        for line in self:
            if line.sale_order_id.state not in ("draft", "sent"):
                raise ValidationError(
                    "You cannot delete Terms & Conditions after the quotation is confirmed."
                )
        res = super().unlink()
        return res

    # =====================
    # VALIDATION: TOTAL PERCENTAGE ≤ 100%
    # =====================
    @api.constrains('percentage')
    def _validate_total_percentage(self):
        for line in self:
            order = line.sale_order_id
            total = sum(order.term_line_ids.mapped('percentage'))
            if total > 100:
                raise ValidationError(
                    "Total percentage of Terms & Conditions cannot exceed 100%."
                )
