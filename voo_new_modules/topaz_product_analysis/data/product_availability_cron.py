from odoo import models, api
from datetime import date, timedelta


class ProductAvailabilityCron(models.Model):
    _inherit = "product.availability.daily"

    @api.model
    def cron_compute_daily_availability(self):
        today = date.today()
        start_date = today - timedelta(days=90)

        self.env["product.availability.daily"].search([("date", "<", start_date)]).unlink()

        products = self.env["product.product"].search([("active", "=", True)])
        locations = self.env["stock.location"].search([("usage", "=", "internal"), ("product_analysis", "=", True)])

        for product in products:
            for location in locations:
                on_hand = product.with_context(to_date=today, location=location.id).qty_available
                vals = {
                    "product_id": product.id,
                    "location_id": location.id,
                    "date": today,
                    "on_hand": on_hand,
                }
                existing = self.search([("product_id", "=", product.id),
                                        ("location_id", "=", location.id),
                                        ("date", "=", today)])
                if existing:
                    existing.write(vals)
                else:
                    self.create(vals)
