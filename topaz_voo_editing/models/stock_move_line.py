# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    # vendor_ids = fields.Many2many(
    #     comodel_name='res.partner',
    #     string="Vendors",
    #     compute="_compute_vendor_ids",
    #     store=True,
    #     readonly=True,
    # )

    # @api.depends('product_id')
    # def _compute_vendor_ids(self):
    #     if not self:
    #         return

    #     move_line_ids = self.ids
    #     self.env.cr.execute("""
    #         SELECT sml.id AS move_line_id, psi.partner_id
    #         FROM stock_move_line sml
    #         JOIN product_product pp ON sml.product_id = pp.id
    #         JOIN product_template pt ON pp.product_tmpl_id = pt.id
    #         JOIN product_supplierinfo psi ON psi.product_tmpl_id = pt.id
    #         WHERE sml.id = ANY(%s)
    #     """, (move_line_ids,))

    #     results = self.env.cr.fetchall()
    #     vendor_map = {}
    #     for move_line_id, partner_id in results:
    #         vendor_map.setdefault(move_line_id, []).append(partner_id)

    #     for line in self:
    #         partner_ids = vendor_map.get(line.id, [])
    #         line.vendor_ids = [(6, 0, partner_ids)] if partner_ids else [(5, 0, 0)]
