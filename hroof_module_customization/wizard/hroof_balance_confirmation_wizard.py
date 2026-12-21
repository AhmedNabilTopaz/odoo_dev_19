import re
from datetime import date

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.fields import Command

try:
    from num2words import num2words
except ImportError:  # pragma: no cover - num2words ships with Odoo
    num2words = None


class HroofBalanceConfirmationWizard(models.TransientModel):
    """Balance confirmation (مصادقة رصيد) sent to a customer / supplier on
    behalf of the company's auditors.

    The open items are computed *as at* ``balance_date``: reconciliations
    dated after the cut-off are ignored, so a confirmation for last year-end
    still shows the invoices that were open on that day.
    """
    _name = 'hroof.balance.confirmation.wizard'
    _description = 'Balance Confirmation Wizard'
    _inherit = ['hroof.report.label.mixin', 'hroof.report.lang.mixin']

    # ------------------------------------------------------------------
    # Fields
    # ------------------------------------------------------------------
    partner_id = fields.Many2one(
        'res.partner', string='Counterparty', required=True)
    partner_type = fields.Selection(
        [('customer', 'Customer'), ('supplier', 'Supplier')],
        string='Partner Type', required=True, default='customer',
        help="Customer: receivable items are confirmed. "
             "Supplier: payable items are confirmed.")
    company_id = fields.Many2one(
        'res.company', string='Company', required=True,
        default=lambda self: self.env.company)
    currency_id = fields.Many2one(
        'res.currency', string='Currency', related='company_id.currency_id', readonly=True)

    reference = fields.Char(
        string='Reference', readonly=True, copy=False,
        help="Assigned automatically (BC/<year>/0001) the first time the "
             "confirmation is printed.")
    date = fields.Date(
        string='Date', required=True, default=fields.Date.context_today)
    balance_date = fields.Date(
        string='Balance as at', required=True,
        default=lambda self: self._default_balance_date())
    partner_attn = fields.Char(
        string='Attention', help="Contact person / department at the counterparty.")

    audit_firm_name = fields.Char(string='Audit Firm')
    audit_partner_name = fields.Char(string='Audit Partner / Manager')
    audit_address = fields.Char(string='Auditor Address')
    audit_email = fields.Char(string='Auditor Email')
    audit_phone = fields.Char(string='Auditor Phone')
    reply_days = fields.Integer(string='Reply Within (days)', default=10)
    signatory_name = fields.Char(
        string='Authorized Signatory',
        help="Printed in the 'Authorized by' box. Leave empty to sign by hand.")

    balance_amount = fields.Monetary(
        string='Balance', currency_field='currency_id', readonly=True,
        help="Signed balance: positive = due from the counterparty, "
             "negative = due to the counterparty.")
    line_ids = fields.One2many(
        'hroof.balance.confirmation.line', 'wizard_id', string='Open Items', readonly=True)

    # ------------------------------------------------------------------
    # Defaults / onchanges
    # ------------------------------------------------------------------
    @api.model
    def _default_balance_date(self):
        today = fields.Date.context_today(self)
        return date(today.year - 1, 12, 31)

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        company = self.env['res.company'].browse(res.get('company_id')) or self.env.company
        defaults = {
            'audit_firm_name': company.hroof_audit_firm_name,
            'audit_partner_name': company.hroof_audit_partner_name,
            'audit_address': company.hroof_audit_address,
            'audit_email': company.hroof_audit_email,
            'audit_phone': company.hroof_audit_phone,
            'reply_days': company.hroof_audit_reply_days or 10,
            'signatory_name': company.hroof_bc_signatory_name,
        }
        for fname, value in defaults.items():
            if fname in fields_list and not res.get(fname) and value:
                res[fname] = value
        partner = self.env['res.partner'].browse(res.get('partner_id'))
        if 'partner_type' in fields_list and partner and not self.env.context.get('default_partner_type'):
            res['partner_type'] = self._guess_partner_type(partner)
        return res

    @api.model
    def _guess_partner_type(self, partner):
        partner = partner.commercial_partner_id
        if partner.supplier_rank and not partner.customer_rank:
            return 'supplier'
        return 'customer'

    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        if self.partner_id:
            self.partner_type = self._guess_partner_type(self.partner_id)
        self._onchange_compute_lines()

    @api.onchange('partner_type', 'balance_date', 'company_id')
    def _onchange_compute_lines(self):
        if self.partner_id and self.balance_date and self.company_id:
            vals, total = self._get_open_item_vals()
            self.line_ids = [Command.clear()] + [Command.create(v) for v in vals]
            self.balance_amount = total
        else:
            self.line_ids = [Command.clear()]
            self.balance_amount = 0.0

    @api.constrains('date', 'balance_date')
    def _check_dates(self):
        for rec in self:
            if rec.date and rec.balance_date and rec.balance_date > rec.date:
                raise UserError(_("The 'Balance as at' date cannot be after the confirmation date."))

    # ------------------------------------------------------------------
    # Computation
    # ------------------------------------------------------------------
    def _get_account_type(self):
        self.ensure_one()
        return 'liability_payable' if self.partner_type == 'supplier' else 'asset_receivable'

    def _get_item_type(self, move):
        if move.origin_payment_id:
            return 'payment'
        return {
            'out_invoice': 'out_invoice',
            'out_refund': 'out_refund',
            'out_receipt': 'out_invoice',
            'in_invoice': 'in_invoice',
            'in_refund': 'in_refund',
            'in_receipt': 'in_invoice',
        }.get(move.move_type, 'entry')

    def _get_open_item_vals(self):
        """Open items of the partner as at ``balance_date``.

        The residual of every journal item is rebuilt from its partial
        reconciliations whose ``max_date`` is on or before the cut-off, so
        payments made after the balance date do not hide an item.
        """
        self.ensure_one()
        cutoff = self.balance_date
        commercial = self.partner_id.commercial_partner_id
        amls = self.env['account.move.line'].search([
            ('partner_id', 'child_of', commercial.id),
            ('company_id', '=', self.company_id.id),
            ('account_id.account_type', '=', self._get_account_type()),
            ('parent_state', '=', 'posted'),
            ('date', '<=', cutoff),
        ], order='date, id')
        currency = self.company_id.currency_id
        vals, total = [], 0.0
        for aml in amls:
            residual = aml.balance
            residual -= sum(p.amount for p in aml.matched_credit_ids if p.max_date and p.max_date <= cutoff)
            residual += sum(p.amount for p in aml.matched_debit_ids if p.max_date and p.max_date <= cutoff)
            if currency.is_zero(residual):
                continue
            move = aml.move_id
            total += residual
            vals.append({
                'date': aml.date,
                'reference': move.name if move.name and move.name != '/' else (move.ref or ''),
                'item_type': self._get_item_type(move),
                'date_maturity': aml.date_maturity if move.is_invoice(include_receipts=True) else False,
                'balance': residual,
            })
        return vals, currency.round(total)

    def _prepare_confirmation(self):
        self.ensure_one()
        vals, total = self._get_open_item_vals()
        self.line_ids = [Command.clear()] + [Command.create(v) for v in vals]
        self.balance_amount = total
        if not self.reference:
            self.reference = self.env['ir.sequence'].with_company(self.company_id).with_context(
                ir_sequence_date=self.balance_date,
            ).next_by_code('hroof.balance.confirmation') or '/'
        return True

    # ------------------------------------------------------------------
    # Print actions
    # ------------------------------------------------------------------
    def action_print_hroof_confirmation_ar(self):
        self.ensure_one()
        self._prepare_confirmation()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_balance_confirmation', self.HROOF_LANG_AR)

    def action_print_hroof_confirmation_en(self):
        self.ensure_one()
        self._prepare_confirmation()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_balance_confirmation', self.HROOF_LANG_EN)

    # ------------------------------------------------------------------
    # Report helpers (called from the QWeb template)
    # ------------------------------------------------------------------
    _AR_CURRENCY = {
        'SAR': ('ريال', 'ريال سعودي', 'هللة'),
        'AED': ('درهم', 'درهم إماراتي', 'فلس'),
        'KWD': ('دينار', 'دينار كويتي', 'فلس'),
        'BHD': ('دينار', 'دينار بحريني', 'فلس'),
        'OMR': ('ريال', 'ريال عماني', 'بيسة'),
        'QAR': ('ريال', 'ريال قطري', 'درهم'),
        'EGP': ('جنيه', 'جنيه مصري', 'قرش'),
        'USD': ('دولار', 'دولار أمريكي', 'سنت'),
        'EUR': ('يورو', 'يورو', 'سنت'),
    }
    _EN_CURRENCY = {
        'SAR': ('SR', 'Saudi Riyals', 'halalas'),
        'AED': ('AED', 'UAE Dirhams', 'fils'),
        'USD': ('USD', 'US Dollars', 'cents'),
        'EUR': ('EUR', 'Euros', 'cents'),
    }

    def bc_is_ar(self):
        lang = self.env.context.get('lang') or self.env.user.lang or ''
        return lang.startswith('ar')

    def bc_date(self, value):
        """dd/MM/yyyy in English, yyyy/MM/dd in Arabic (Western digits)."""
        if not value:
            return ''
        return value.strftime('%Y/%m/%d' if self.bc_is_ar() else '%d/%m/%Y')

    def bc_amount(self, value):
        """Absolute amount with thousands separator and 2 decimals."""
        digits = self.currency_id.decimal_places if self.currency_id else 2
        return '{:,.{d}f}'.format(abs(value or 0.0), d=digits)

    def bc_line_amount(self, line):
        """Line amount signed in the direction of the total balance, so the
        lines add up to the (absolute) total printed below them."""
        digits = self.currency_id.decimal_places if self.currency_id else 2
        sign = 1 if self.bc_due_from_partner() else -1
        return '{:,.{d}f}'.format((line.balance or 0.0) * sign, d=digits)

    def bc_currency_label(self):
        """Short currency label: 'SR' / 'ريال'."""
        code = self.currency_id.name
        if self.bc_is_ar():
            return self._AR_CURRENCY.get(code, (self.currency_id.symbol,))[0]
        return self._EN_CURRENCY.get(code, (self.currency_id.symbol or code,))[0]

    def bc_due_from_partner(self):
        """True when the counterparty owes the company."""
        return (self.balance_amount or 0.0) >= 0

    def bc_amount_in_words(self):
        """Amount in words, e.g. 'Twenty-five thousand three hundred Saudi
        Riyals only' / 'فقط خمسة وعشرون ألفاً وثلاثمائة ريال سعودي لا غير'."""
        amount = abs(self.balance_amount or 0.0)
        if num2words is None:
            return ''
        currency = self.currency_id
        integer = int(amount)
        fraction = int(round((amount - integer) * (10 ** (currency.decimal_places or 2))))
        if self.bc_is_ar():
            names = self._AR_CURRENCY.get(currency.name, (currency.symbol, currency.full_name or currency.name, ''))
            words = self._ar_words(integer)
            text = 'فقط %s %s' % (words, names[1])
            if fraction:
                text += ' و%s %s' % (self._ar_words(fraction), names[2] or '')
            return re.sub(r'\s+', ' ', text + ' لا غير').strip()
        names = self._EN_CURRENCY.get(currency.name, (currency.name, currency.full_name or currency.name, 'cents'))
        words = self._en_words(integer)
        text = '%s %s' % (words, names[1])
        if fraction:
            text += ' and %s %s' % (self._en_words(fraction).lower(), names[2])
        text += ' only'
        return text[:1].upper() + text[1:]

    @staticmethod
    def _ar_words(number):
        text = num2words(number, lang='ar')
        text = re.sub(r'\s+', ' ', text).strip()
        # num2words separates the conjunction: "خمسة و عشرون" -> "خمسة وعشرون"
        return re.sub(r'(^|\s)و\s+', r'\1و', text)

    @staticmethod
    def _en_words(number):
        text = num2words(number, lang='en').replace(',', '')
        return re.sub(r'\s+', ' ', text).strip()

    def bc_reply_days_ar(self):
        days = self.reply_days or 0
        if days == 1:
            return 'يوم واحد'
        if days == 2:
            return 'يومين'
        if 3 <= days <= 10:
            return '%s أيام' % days
        return '%s يوماً' % days

    def bc_item_label(self, item_type):
        labels = {
            'out_invoice': ('Customer invoice', 'فاتورة عميل'),
            'out_refund': ('Credit note', 'إشعار دائن'),
            'in_invoice': ('Vendor bill', 'فاتورة مورد'),
            'in_refund': ('Vendor credit note', 'إشعار مدين'),
            'payment': ('Payment', 'دفعة'),
            'entry': ('Journal entry', 'قيد يومية'),
        }
        en, ar = labels.get(item_type, labels['entry'])
        return ar if self.bc_is_ar() else en

    def bc_company_address(self):
        company = self.company_id
        if self.bc_is_ar() and company.hroof_address_ar:
            return company.hroof_address_ar
        city_zip = ' '.join(filter(None, [company.city, company.zip]))
        return ', '.join(filter(None, [company.street, company.street2, city_zip]))

    def bc_partner_address(self):
        partner = self.partner_id
        if not partner:
            return ''
        parts = []
        if partner.street:
            parts.append(partner.street)
        if partner.street2:
            parts.append(partner.street2)
        city_zip = ' '.join(filter(None, [partner.city, partner.zip]))
        if city_zip:
            parts.append(city_zip)
        if partner.state_id:
            parts.append(partner.state_id.name)
        if partner.country_id:
            parts.append(partner.country_id.name)
        return ', '.join(parts)

    def bc_partner_cr(self):
        partner = self.partner_id
        if partner and hasattr(partner, 'company_registry') and partner.company_registry:
            return partner.company_registry
        return False

    def bc_value(self, value, placeholder_en=None, placeholder_ar=None):
        """Field value, or '------------------' if blank."""
        if value:
            return value
        return '------------------'


class HroofBalanceConfirmationLine(models.TransientModel):
    _name = 'hroof.balance.confirmation.line'
    _description = 'Balance Confirmation Open Item'
    _order = 'date, id'

    wizard_id = fields.Many2one(
        'hroof.balance.confirmation.wizard', required=True, ondelete='cascade')
    currency_id = fields.Many2one('res.currency', related='wizard_id.currency_id')
    date = fields.Date(string='Date')
    reference = fields.Char(string='Reference')
    item_type = fields.Selection([
        ('out_invoice', 'Customer invoice'),
        ('out_refund', 'Credit note'),
        ('in_invoice', 'Vendor bill'),
        ('in_refund', 'Vendor credit note'),
        ('payment', 'Payment'),
        ('entry', 'Journal entry'),
    ], string='Open Item')
    date_maturity = fields.Date(string='Due Date')
    balance = fields.Monetary(string='Amount', currency_field='currency_id')
