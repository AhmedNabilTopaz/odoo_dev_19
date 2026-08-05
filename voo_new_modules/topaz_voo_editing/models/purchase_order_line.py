from odoo import fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    product_barcode_voo = fields.Char(
        string="Barcode",
        related="product_id.barcode",
        store=True,
        readonly=True,
    )

    def write(self, vals):
        if 'price_unit' in vals:
            for line in self:
                old_price = line.price_unit
                new_price = vals['price_unit']
                if old_price != new_price:
                    line.order_id.message_post(
                        body=(
                            f"{old_price} → {new_price} (unit price)"
                        )
                    )
        return super().write(vals)
