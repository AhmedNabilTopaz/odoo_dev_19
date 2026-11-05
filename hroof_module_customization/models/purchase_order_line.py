from odoo import fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    receipt_delivery_status = fields.Selection(
        selection=[
            ('delivered', 'Delivered'),
            ('partial', 'Partially delivered'),
            ('not_delivered', 'Not delivered'),
        ],
        string="Receipt Delivery Status",
        default='delivered',
        copy=True,
    )
    receipt_description = fields.Text(
        string="Receipt Description",
        copy=True,
        help="Description printed on the works receipt voucher. "
             "When empty, the purchase order line description is used.",
    )
    receipt_line_notes = fields.Char(
        string="Receipt Notes",
        copy=True,
        help="Optional line note printed in the notes column of the works receipt voucher.",
    )

    def get_hroof_receipt_status_label(self):
        """Translated label of the delivery status used on the voucher."""
        self.ensure_one()
        selection = self._fields['receipt_delivery_status']._description_selection(self.env)
        return dict(selection).get(self.receipt_delivery_status or 'delivered', '')
