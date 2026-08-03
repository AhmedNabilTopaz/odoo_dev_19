from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    sub_total_received = fields.Monetary(
        string="SubTotal Received",
        compute="_compute_amount_received",
        store=True,
        currency_field="currency_id",
    )

    product_barcode = fields.Char(
        string="Barcode",
        related="product_id.barcode",
        store=True,
        readonly=True,
    )

    price_tax_received = fields.Monetary(
        string="Price Tax Received",
        compute="_compute_amount_received",
        store=True,
        currency_field="currency_id",
    )

    price_total_received = fields.Monetary(
        string="Price Total Received",
        compute="_compute_amount_received",
        store=True,
        currency_field="currency_id",
    )

    @api.depends(
        'qty_received',
        'price_unit',
        'discount',
        'tax_ids',
        'currency_id',
        'product_id',
        'order_id.partner_id',
    )
    def _compute_amount_received(self):
        for line in self:
            if line.display_type:
                line.sub_total_received = 0.0
                line.price_tax_received = 0.0
                line.price_total_received = 0.0
                continue

            qty = line.qty_received or 0.0
            price = line.price_unit or 0.0
            discount = line.discount or 0.0

            discounted_price = price * (1 - discount / 100.0)

            taxes_res = line.tax_ids.compute_all(
                discounted_price,
                quantity=qty,
                currency=line.currency_id,
                product=line.product_id,
                partner=line.order_id.partner_id,
            )

            line.sub_total_received = taxes_res['total_excluded']
            line.price_tax_received = taxes_res['total_included'] - taxes_res['total_excluded']
            line.price_total_received = taxes_res['total_included']



    def _convert_to_tax_base_line_dict_received(self):
        """ Convert the current record to a dictionary in order to use the generic taxes computation method. """
        self.ensure_one()
        # subtotal = self.price_unit * self.qty_received * (1 - (self.discount or 0.0) / 100.0)
        vals= self.env['account.tax']._convert_to_tax_base_line_dict(
            self,
            partner=self.order_id.partner_id,
            currency=self.order_id.currency_id,
            product=self.product_id,
            taxes=self.taxes_id,
            price_unit=self.price_unit,
            quantity=self.qty_received,  # 🔑 use qty_received instead of product_qty
            price_subtotal=self.price_unit * self.qty_received,  # 🔑 base subtotal on qty_received
            # discount=self.discount
        )
        vals.update({"discount": self.discount})
        return vals
