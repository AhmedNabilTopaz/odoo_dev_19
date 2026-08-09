# models/bol_cost_suggestion_wizard.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class BolCostSuggestionWizard(models.TransientModel):
    _name = 'bol.cost.suggestion.wizard'
    _description = 'Suggest Landed Cost from Bill of Lading GL Entries'

    landed_cost_line_id = fields.Many2one(
        'stock.landed.cost.lines',
        string='Landed Cost Line',
        required=True,
        readonly=True,
    )
    bol_value = fields.Char(
        string='Bill of Lading',
        readonly=True,
    )
    account_id = fields.Many2one(
        'account.account',
        string='Account to Filter',
        required=True,
        help='Auto-detected from product. You may override this.',
    )
    line_ids = fields.One2many(
        'bol.cost.suggestion.wizard.line',
        'wizard_id',
        string='Matching GL Entries',
        readonly=True,
    )
    total_debit = fields.Monetary(
        compute='_compute_totals', currency_field='currency_id'
    )
    total_credit = fields.Monetary(
        compute='_compute_totals', currency_field='currency_id'
    )
    net_balance = fields.Monetary(
        compute='_compute_totals', currency_field='currency_id'
    )
    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id,
    )
    has_currency_warning = fields.Boolean(compute='_compute_totals')
    current_cost = fields.Float(
        string='Current Cost on Line',
        readonly=True,
    )

    @api.depends('line_ids.debit', 'line_ids.credit', 'line_ids.currency_id')
    def _compute_totals(self):
        for wiz in self:
            currencies = wiz.line_ids.mapped('currency_id')
            wiz.has_currency_warning = len(currencies) > 1
            wiz.total_debit = sum(wiz.line_ids.mapped('debit'))
            wiz.total_credit = sum(wiz.line_ids.mapped('credit'))
            wiz.net_balance = wiz.total_debit - wiz.total_credit

    def _get_account_from_product(self, product, company):
        """
        Detect the expense/stock account from the product.
        Returns account or None — never raises, caller decides.
        """
        if not product:
            return None
        # Landed cost products typically use stock_input or a dedicated
        # expense account. Check the product's supplier taxes account first,
        # then fall back to the product category stock account.
        accounts = product.product_tmpl_id.get_product_accounts()
        # 'expense' is the vendor bill account for this product
        return accounts.get('expense') or accounts.get('stock_input')

    @api.model
    def _build_domain(self, bol, account_id):
        return [
            ('account_id', '=', account_id),
            ('move_id.state', '=', 'posted'),
            ('company_id', '=', self.env.company.id),
        ]

    def action_refresh(self):
        """Re-query GL lines with current account_id selection."""
        self.ensure_one()
        if not self.account_id:
            raise UserError(_(
                "Both a Bill of Lading value and an Account are required "
                "to search the General Ledger."
            ))
        domain = self._build_domain(self.bol_value, self.account_id.id)
        move_lines = self.env['account.move.line'].search(
            domain, order='date asc, id asc'
        )
        # Rebuild wizard lines
        self.line_ids.unlink()
        vals = []
        for aml in move_lines:
            vals.append({
                'wizard_id': self.id,
                'move_line_id': aml.id,
                'date': aml.date,
                'move_name': aml.move_id.name,
                'partner_name': aml.partner_id.name or '',
                'label': aml.name or '',
                'debit': aml.debit,
                'credit': aml.credit,
                'balance': aml.balance,
                'currency_id': aml.company_currency_id.id,
            })
        self.env['bol.cost.suggestion.wizard.line'].create(vals)
        # Return same wizard (stay open)
        return {
            'type': 'ir.actions.act_window',
            'res_model': self._name,
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }

    def action_apply(self):
        """Write net_balance into the landed cost line's priceunit if BOL exists."""
        self.ensure_one()

        if not self.landed_cost_line_id or not self.landed_cost_line_id.bill_of_lading:
            raise UserError(_(
                "Cannot apply: Landed Cost Line has no existing BOL."
            ))

        if not self.line_ids:
            raise UserError(_(
                "No GL entries found. Refresh first or check your BOL / Account."
            ))

        # Apply net_balance to priceunit
        self.landed_cost_line_id.write({'price_unit': self.net_balance})

        return {'type': 'ir.actions.act_window_close'}


class BolCostSuggestionWizardLine(models.TransientModel):
    _name = 'bol.cost.suggestion.wizard.line'
    _description = 'BOL Suggestion Wizard — GL Line'

    wizard_id = fields.Many2one(
        'bol.cost.suggestion.wizard', required=True, ondelete='cascade'
    )
    move_line_id = fields.Many2one('account.move.line', readonly=True)
    date = fields.Date(readonly=True)
    move_name = fields.Char(readonly=True)
    partner_name = fields.Char(readonly=True)
    label = fields.Char(readonly=True)
    debit = fields.Monetary(currency_field='currency_id', readonly=True)
    credit = fields.Monetary(currency_field='currency_id', readonly=True)
    balance = fields.Monetary(currency_field='currency_id', readonly=True)
    currency_id = fields.Many2one('res.currency', readonly=True)