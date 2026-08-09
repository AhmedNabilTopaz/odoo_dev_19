from odoo import models


class SaleReport(models.Model):
    _inherit = "sale.report"

    def _select_additional_fields(self):
        res = super()._select_additional_fields()
        return res
