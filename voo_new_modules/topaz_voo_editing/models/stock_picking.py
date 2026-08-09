# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    # FIX: removed states={'done': [('readonly', True)]} — deprecated in Odoo 17+
    # readonly is now handled in view XML via attrs/invisible
    expense_location_id = fields.Many2one(
        comodel_name='stock.location',
        string="Expense Location",
        readonly=False,
        check_company=True,
    )
    is_expense = fields.Boolean(related="picking_type_id.is_expense")

    purchase_order_id = fields.Many2one(
        comodel_name='purchase.order',
        string="Purchase Order",
        compute="_compute_purchase_order",
        store=False,
    )
    show_po_field = fields.Boolean(
        compute="_compute_show_po_field",
        store=False,
    )

    @api.depends('move_ids.purchase_line_id.order_id')
    def _compute_purchase_order(self):
        for rec in self:
            po = rec.move_ids.mapped('purchase_line_id.order_id')
            rec.purchase_order_id = po[0] if po else False

    @api.depends('name', 'purchase_order_id')
    def _compute_show_po_field(self):
        for rec in self:
            is_return = rec.name and "RTN" in rec.name.upper()
            rec.show_po_field = bool(is_return and rec.purchase_order_id)

    is_fc_group_user = fields.Boolean(
        compute='_compute_is_fc_group_user',
        store=False,
    )

    def _compute_is_fc_group_user(self):
        fc_group = self.env['res.groups'].browse(85)
        for record in self:
            record.is_fc_group_user = fc_group.exists() and fc_group in self.env.user.group_ids

    def button_validate(self):
        res = super().button_validate()

        AccountMove = self.env['account.move'].sudo()
        has_stock_move_link = 'stock_move_id' in AccountMove._fields

        if not has_stock_move_link:
            return res

        for picking in self:
            account_moves = AccountMove.search([
                ('stock_move_id', 'in', picking.move_ids.ids),
                ('state', '=', 'posted'),
            ])
            if account_moves:
                account_moves._post_to_discuss_channel()

        return res

    def delete_to_deleteline(self):
        lines_to_delete = self.move_ids_without_package.filtered(lambda l: l.to_delete)
        lines_to_delete.unlink()

    def select_all_todelete(self):
        for line in self.move_ids_without_package:
            line.to_delete = True

    # @api.depends_context('uid')
    # def _compute_hide_operation_buttons(self):
    #     for record in self:
    #         # BEST PRACTICE: Use the External XML ID of the group
    #         # record.hide_operation_buttons = self.env.user.has_group('your_module.your_group_xml_id')
    #
    #         # IF YOU ABSOLUTELY MUST USE ID 85:
    #         record.hide_operation_buttons = 85 in self.env.user.groups_id.ids