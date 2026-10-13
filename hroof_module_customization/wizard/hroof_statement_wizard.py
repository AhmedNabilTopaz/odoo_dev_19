from datetime import date

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class HroofStatementWizard(models.TransientModel):
    _name = 'hroof.statement.wizard'
    _description = 'Statement of Account Wizard'

    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    company_id = fields.Many2one(
        'res.company', string='Company', required=True,
        default=lambda self: self.env.company)
    currency_id = fields.Many2one(
        'res.currency', string='Currency', related='company_id.currency_id', readonly=True)
    date_from = fields.Date(
        string='From', required=True, default=lambda self: self._default_date_from())
    date_to = fields.Date(
        string='To', required=True, default=fields.Date.context_today)

    # Computed statement data (populated by _prepare_statement)
    opening_balance = fields.Monetary(
        string='Opening Balance', currency_field='currency_id', readonly=True)
    total_invoiced = fields.Monetary(
        string='Total Invoiced', currency_field='currency_id', readonly=True)
    total_payments = fields.Monetary(
        string='Payments & Credit Notes', currency_field='currency_id', readonly=True)
    balance_due = fields.Monetary(
        string='Balance Due', currency_field='currency_id', readonly=True)
    aging_not_due = fields.Monetary(
        string='Not yet due', currency_field='currency_id', readonly=True)
    aging_1_30 = fields.Monetary(
        string='1-30 days', currency_field='currency_id', readonly=True)
    aging_31_60 = fields.Monetary(
        string='31-60 days', currency_field='currency_id', readonly=True)
    aging_61_90 = fields.Monetary(
        string='61-90 days', currency_field='currency_id', readonly=True)
    aging_over_90 = fields.Monetary(
        string='Over 90 days', currency_field='currency_id', readonly=True)
    aging_total_overdue = fields.Monetary(
        string='Total overdue', currency_field='currency_id', readonly=True)
    line_ids = fields.One2many(
        'hroof.statement.line', 'wizard_id', string='Statement Lines', readonly=True)

    @api.model
    def _default_date_from(self):
        today = fields.Date.context_today(self)
        return date(today.year, 1, 1)

    @api.constrains('date_from', 'date_to')
    def _check_dates(self):
        for rec in self:
            if rec.date_from and rec.date_to and rec.date_from > rec.date_to:
                raise UserError(_('The start date must be earlier than the end date.'))

    # ------------------------------------------------------------------
    # Computation
    # ------------------------------------------------------------------
    def _get_receivable_domain(self):
        self.ensure_one()
        return [
            ('partner_id', '=', self.partner_id.id),
            ('company_id', '=', self.company_id.id),
            ('account_id.account_type', '=', 'asset_receivable'),
            ('parent_state', '=', 'posted'),
        ]

    def _get_move_description(self, move):
        if move.origin_payment_id:
            return 'Payment received'
        return {
            'out_invoice': 'Customer invoice',
            'out_refund': 'Credit note',
            'out_receipt': 'Sales receipt',
            'in_invoice': 'Vendor bill',
            'in_refund': 'Vendor credit note',
        }.get(move.move_type, 'Journal entry')

    def _prepare_statement(self):
        """Compute the statement, its totals and the aging summary."""
        self.ensure_one()
        self.line_ids.unlink()
        Aml = self.env['account.move.line']
        base_domain = self._get_receivable_domain()

        opening = Aml.search(base_domain + [('date', '<', self.date_from)])
        self.opening_balance = sum(opening.mapped('balance'))

        period = Aml.search(base_domain + [
            ('date', '>=', self.date_from),
            ('date', '<=', self.date_to),
        ], order='date, id')

        rows = []
        running = self.opening_balance
        total_debit = 0.0
        total_credit = 0.0
        seen = set()
        for move in period.move_id:
            if move.id in seen:
                continue
            seen.add(move.id)
            move_lines = period.filtered(lambda l, m=move: l.move_id.id == m.id)
            debit = sum(move_lines.mapped('debit'))
            credit = sum(move_lines.mapped('credit'))
            if self.currency_id.is_zero(debit) and self.currency_id.is_zero(credit):
                continue
            running += debit - credit
            total_debit += debit
            total_credit += credit
            is_invoice = move.is_invoice(include_receipts=True)
            rows.append((0, 0, {
                'date': move.date,
                'reference': move.name if move.name and move.name != '/' else (move.ref or ''),
                'description': self._get_move_description(move),
                'date_maturity': (move.invoice_date_due or False) if is_invoice else False,
                'debit': debit,
                'credit': credit,
                'balance': running,
            }))

        self.line_ids = rows
        self.total_invoiced = total_debit
        self.total_payments = total_credit
        self.balance_due = self.opening_balance + total_debit - total_credit
        self._prepare_aging()
        return True

    def _prepare_aging(self):
        """Aging of the open receivable items as of date_to."""
        self.ensure_one()
        Aml = self.env['account.move.line']
        domain = self._get_receivable_domain() + [
            ('date', '<=', self.date_to),
            ('reconciled', '=', False),
        ]
        buckets = {'not_due': 0.0, '1_30': 0.0, '31_60': 0.0, '61_90': 0.0, 'over_90': 0.0}
        for aml in Aml.search(domain):
            residual = aml.amount_residual
            if self.currency_id.is_zero(residual):
                continue
            maturity = aml.date_maturity or aml.date
            days = (self.date_to - maturity).days
            if days < 0:
                buckets['not_due'] += residual
            elif days <= 30:
                buckets['1_30'] += residual
            elif days <= 60:
                buckets['31_60'] += residual
            elif days <= 90:
                buckets['61_90'] += residual
            else:
                buckets['over_90'] += residual

        self.aging_not_due = buckets['not_due']
        self.aging_1_30 = buckets['1_30']
        self.aging_31_60 = buckets['31_60']
        self.aging_61_90 = buckets['61_90']
        self.aging_over_90 = buckets['over_90']
        self.aging_total_overdue = (
            buckets['1_30'] + buckets['31_60'] + buckets['61_90'] + buckets['over_90'])

    def action_print_statement(self):
        self.ensure_one()
        self._prepare_statement()
        return self.env.ref(
            'hroof_module_customization.action_hroof_statement').report_action(self)


class HroofStatementLine(models.TransientModel):
    _name = 'hroof.statement.line'
    _description = 'Statement of Account Line'
    _order = 'date, id'

    wizard_id = fields.Many2one(
        'hroof.statement.wizard', required=True, ondelete='cascade')
    currency_id = fields.Many2one(
        'res.currency', related='wizard_id.currency_id')
    date = fields.Date(string='Date')
    reference = fields.Char(string='Reference')
    description = fields.Char(string='Description')
    date_maturity = fields.Date(string='Due Date')
    debit = fields.Monetary(string='Debit', currency_field='currency_id')
    credit = fields.Monetary(string='Credit', currency_field='currency_id')
    balance = fields.Monetary(string='Balance', currency_field='currency_id')
