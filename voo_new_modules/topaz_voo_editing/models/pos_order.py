# -*- coding: utf-8 -*-
from odoo import fields, models


class PosOrder(models.Model):
    _inherit = 'pos.order'

    purchase_date = fields.Datetime(string='Purchase Time')

    def _get_invoice_lines_values(self, line_values, pos_line, move_type):
        vals = super()._get_invoice_lines_values(line_values, pos_line, move_type)
        analytic_account = self.config_id.analytic_account_id
        if analytic_account and vals.get('product_id'):
            vals['analytic_distribution'] = {str(analytic_account.id): 100.0}
        return vals


class PosConfig(models.Model):
    _inherit = 'pos.config'

    vending_machine_id = fields.Many2one(
        comodel_name='vending.machine',
        string='Vending Machine',
        help='Vending machine linked to this Point of Sale.',
    )
    analytic_account_id = fields.Many2one(
        comodel_name='account.analytic.account',
        string='Analytic Account',
        help='Default analytic account for invoice lines created from this POS.',
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]",
        company_dependent=True,
    )
