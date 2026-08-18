from odoo import fields, models,api


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    product_barcode_voo = fields.Char(
        string="Barcode",
        related="product_id.barcode",
        store=True,
        readonly=True,
    )

    # Updated the dependency to listen for product_uom_id
    @api.depends('product_qty', 'product_uom_id', 'partner_id')
    def _compute_price_unit_and_date_planned_and_name(self):
        super()._compute_price_unit_and_date_planned_and_name()

        for line in self:
            if not line.product_id or not line.order_id.partner_id:
                continue

            # 1. DIRECT SEARCH: Bypass _select_seller to ignore the 1.00 Box minimum quantity rule
            seller = self.env['product.supplierinfo'].search([
                ('partner_id', '=', line.order_id.partner_id.id),
                '|',
                ('product_id', '=', line.product_id.id),
                ('product_tmpl_id', '=', line.product_id.product_tmpl_id.id)
            ], limit=1)

            if seller:
                vendor_uom = getattr(seller, 'product_uom_id', False)

                if vendor_uom and line.product_uom_id:

                    # 2. SCENARIO A: The user selected "Units" on the PO Line -> Divide the price
                    if vendor_uom.relative_uom_id == line.product_uom_id:
                        if getattr(vendor_uom, 'relative_factor', 0) > 0:
                            line.price_unit = seller.price / vendor_uom.relative_factor

                    # 3. SCENARIO B: The user selected "Box" on the PO Line -> Keep the bulk price
                    elif vendor_uom == line.product_uom_id:
                        line.price_unit = seller.price