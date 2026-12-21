from collections import defaultdict
from datetime import date

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.fields import Command
from odoo.tools.misc import format_date, formatLang


class HroofStatementWizard(models.TransientModel):
    _name = 'hroof.statement.wizard'
    _description = 'Statement of Account Wizard'
    _inherit = ['hroof.report.label.mixin', 'hroof.report.lang.mixin']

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
        string='Total Debit', currency_field='currency_id', readonly=True)
    total_payments = fields.Monetary(
        string='Total Credit', currency_field='currency_id', readonly=True)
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
    def _get_statement_domain(self):
        self.ensure_one()
        commercial = self.partner_id.commercial_partner_id or self.partner_id
        return [
            ('partner_id.commercial_partner_id', '=', commercial.id),
            ('company_id', '=', self.company_id.id),
            ('account_id.account_type', 'in', ('asset_receivable', 'liability_payable')),
            ('parent_state', '=', 'posted'),
        ]

    def _get_receivable_domain(self):
        return self._get_statement_domain()

    def _get_move_description(self, move):
        if move.origin_payment_id:
            if move.origin_payment_id.payment_type == 'outbound':
                return self.env._('Payment sent')
            return self.env._('Payment received')
        return {
            'out_invoice': self.env._('Customer invoice'),
            'out_refund': self.env._('Credit note'),
            'out_receipt': self.env._('Sales receipt'),
            'in_invoice': self.env._('Vendor bill'),
            'in_refund': self.env._('Vendor credit note'),
            'in_receipt': self.env._('Purchase receipt'),
        }.get(move.move_type, self.env._('Journal entry'))

    def _prepare_statement(self):
        """Compute the statement, its totals and the aging summary."""
        self.ensure_one()
        Aml = self.env['account.move.line']
        currency = self.currency_id
        base_domain = self._get_statement_domain()

        opening = Aml.search(base_domain + [('date', '<', self.date_from)])
        self.opening_balance = currency.round(sum(opening.mapped('balance')))

        period = Aml.search(base_domain + [
            ('date', '>=', self.date_from),
            ('date', '<=', self.date_to),
        ], order='date, move_id, id')

        lines_by_move = defaultdict(list)
        for aml in period:
            lines_by_move[aml.move_id].append(aml)

        ordered_moves = sorted(lines_by_move, key=lambda m: (m.date, m.id))

        rows = [Command.clear()]
        running = self.opening_balance
        total_debit = 0.0
        total_credit = 0.0
        for move in ordered_moves:
            move_lines = lines_by_move[move]
            debit = sum(l.debit for l in move_lines)
            credit = sum(l.credit for l in move_lines)
            if currency.is_zero(debit) and currency.is_zero(credit):
                continue
            running = currency.round(running + debit - credit)
            total_debit += debit
            total_credit += credit
            is_invoice = move.is_invoice(include_receipts=True)
            rows.append(Command.create({
                'date': move.date,
                'reference': move.name if move.name and move.name != '/' else (move.ref or ''),
                'description': self._get_move_description(move),
                'date_maturity': (move.invoice_date_due or False) if is_invoice else False,
                'debit': currency.round(debit),
                'credit': currency.round(credit),
                'balance': running,
            }))

        self.line_ids = rows
        self.total_invoiced = currency.round(total_debit)
        self.total_payments = currency.round(total_credit)
        self.balance_due = currency.round(self.opening_balance + total_debit - total_credit)
        self._prepare_aging()
        return True

    def _prepare_aging(self):
        """Aging of the open receivable/payable items as of date_to."""
        self.ensure_one()
        Aml = self.env['account.move.line']
        currency = self.currency_id
        cutoff = self.date_to
        domain = self._get_statement_domain() + [
            ('date', '<=', cutoff),
        ]
        buckets = {'not_due': 0.0, '1_30': 0.0, '31_60': 0.0, '61_90': 0.0, 'over_90': 0.0}
        for aml in Aml.search(domain):
            residual = aml.balance
            residual -= sum(
                p.amount for p in aml.matched_credit_ids
                if p.max_date and p.max_date <= cutoff
            )
            residual += sum(
                p.amount for p in aml.matched_debit_ids
                if p.max_date and p.max_date <= cutoff
            )
            if currency.is_zero(residual):
                continue
            maturity = aml.date_maturity or aml.date
            days = (cutoff - maturity).days
            if days <= 0:
                buckets['not_due'] += residual
            elif days <= 30:
                buckets['1_30'] += residual
            elif days <= 60:
                buckets['31_60'] += residual
            elif days <= 90:
                buckets['61_90'] += residual
            else:
                buckets['over_90'] += residual

        self.aging_not_due = currency.round(buckets['not_due'])
        self.aging_1_30 = currency.round(buckets['1_30'])
        self.aging_31_60 = currency.round(buckets['31_60'])
        self.aging_61_90 = currency.round(buckets['61_90'])
        self.aging_over_90 = currency.round(buckets['over_90'])
        self.aging_total_overdue = currency.round(
            buckets['1_30'] + buckets['31_60'] + buckets['61_90'] + buckets['over_90'])

    # ------------------------------------------------------------------
    # Language / number formatting (Arabic statement)
    # ------------------------------------------------------------------
    # The statement is printed with Western (ASCII) digits in every language,
    # including Arabic, so amounts/dates stay readable for everyone.
    _LATIN_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

    # Printed currency signs whose Arabic form differs from the stored
    # ``res.currency.symbol``.  That field is a plain (non-translated) Char, so
    # e.g. SAR is stored as "SR" and must be localised here to print "ر.س".
    _AR_CURRENCY_SYMBOLS = {
        'SAR': 'ر.س',
        'AED': 'د.إ',
        'QAR': 'ر.ق',
        'KWD': 'د.ك',
        'BHD': 'د.ب',
        'OMR': 'ر.ع.',
        'JOD': 'د.أ',
        'EGP': 'ج.م',
    }

    def _statement_currency_symbol(self, currency):
        """Return the currency sign to print (Arabic sign when Arabic)."""
        if not currency:
            return ''
        if self._statement_is_arabic():
            return self._AR_CURRENCY_SYMBOLS.get(currency.name, currency.symbol)
        return currency.symbol

    def hroof_label(self, text):
        """Translate a report label into the language the report is rendered in.

        Called from the QWeb template so the *code* translation mechanism is
        used: the English string is the key, ``env._`` resolves the module from
        this method and the language from the rendering environment (which the
        report forces to the user's UI language).  This keeps every label out
        of hard-coded markup and makes it follow the report language.
        """
        return self.env._(text)

    def _statement_is_arabic(self):
        lang = self.env.context.get('lang') or self.env.user.lang or ''
        return lang.startswith('ar')

    def _statement_latin_digits(self, text):
        """Force Western (ASCII) digits and number separators.

        Arabic locales may format numbers with Arabic-Indic digits
        (٠١٢٣٤٥٦٧٨٩) and the U+066B / U+066C separators; the statement must
        always print the default English form instead.
        """
        if not text:
            return text
        return (text.translate(self._LATIN_DIGITS)
                .replace('٫', '.')
                .replace('٬', ','))

    def hroof_format_date(self, value):
        """Format a date as dd/MM/yyyy using Western digits."""
        if not value:
            return ''
        text = format_date(self.env, value, date_format='dd/MM/yyyy')
        return self._statement_latin_digits(text)

    def hroof_format_amount(self, value, currency=None):
        """Format a monetary amount with Western digits without currency symbol (pure number)."""
        if value is False or value is None or value == '':
            return ''
        digits = currency.decimal_places if currency else 2
        number = self._statement_latin_digits(formatLang(self.env, value, digits=digits))
        return number

    def action_print_statement(self):
        self.ensure_one()
        self._prepare_statement()
        return self.env.ref(
            'hroof_module_customization.action_hroof_statement').report_action(self)

    def action_print_hroof_statement_ar(self):
        self.ensure_one()
        self.with_context(lang=self.HROOF_LANG_AR)._prepare_statement()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_statement', self.HROOF_LANG_AR)

    def action_print_hroof_statement_en(self):
        self.ensure_one()
        self.with_context(lang=self.HROOF_LANG_EN)._prepare_statement()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_statement', self.HROOF_LANG_EN)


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
