from dateutil.relativedelta import relativedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = ['sale.order', 'hroof.report.label.mixin', 'hroof.report.lang.mixin']

    service_start_date = fields.Date(
        string="Service Start Date",
        copy=False,
        tracking=True,
    )
    service_end_date = fields.Date(
        string="Service End Date",
        copy=False,
        tracking=True,
    )

    @api.constrains('service_start_date', 'service_end_date')
    def _check_service_dates(self):
        for order in self:
            if (order.service_start_date and order.service_end_date
                    and order.service_end_date < order.service_start_date):
                raise ValidationError(_("Service End Date cannot be before Service Start Date."))

    # Print methods for HROOF reports with specific languages
    def action_print_hroof_quotation_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_quotation', self.HROOF_LANG_AR)

    def action_print_hroof_quotation_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_quotation', self.HROOF_LANG_EN)

    def get_hroof_service_period(self):
        """Return end - start as text, in the largest unit that fits exactly."""
        self.ensure_one()
        start, end = self.service_start_date, self.service_end_date
        if not (start and end) or end < start:
            return ''

        def fmt(n, unit):
            """Localise a count + unit ("3 Months" / "3 أشهر")."""
            if n == 1:
                return self.env._('1 ' + unit)
            if n == 2:
                return self.env._('2 ' + unit + 's')
            if (self.env.lang or '').startswith('ar') and n >= 11:
                return self.env._('%(count)s ' + unit, count=n)
            return self.env._('%(count)s ' + unit + 's', count=n)

        delta = relativedelta(end, start)
        total_days = (end - start).days
        total_months = delta.years * 12 + delta.months

        if total_months and not delta.days:
            if total_months % 12 == 0:
                return fmt(total_months // 12, 'Year')
            return fmt(total_months, 'Month')
        if total_days and total_days % 7 == 0:
            return fmt(total_days // 7, 'Week')
        return fmt(total_days, 'Day')

    def get_hroof_quotation_terms(self):
        """Return quotation terms as a flat list of 6 term strings.
        Each term is a single line with number prefix, matching the reference PDF.
        The template arranges them in a 2-column grid, row-wise: (1,2), (3,4), (5,6).
        """
        payment_term = self.payment_term_id.name if self.payment_term_id else "[PAYMENT TERMS, e.g. 50% advance, 50% on delivery]"
        if self.payment_term_id:
            payment_term = self.hroof_tr(payment_term)
        terms = [
            self.env._("1. This quotation is valid until the date shown above."),
            self.env._("2. Payment: {payment_term}").format(payment_term=payment_term),
            self.env._("3. Work starts after signed approval and the advance payment."),
            self.env._("4. Includes [2] rounds of revisions per deliverable."),
            self.env._("5. Media buying budgets are not included unless listed."),
            self.env._("6. Additional work is quoted separately before it starts."),
        ]
        return terms

    def _hroof_so_analytic_accounts(self):
        """Analytic accounts carried by the SO lines or related invoice lines (like PO)."""
        self.ensure_one()
        Account = self.env['account.analytic.account']
        account_ids = set()
        for line in self.order_line.filtered(lambda l: not l.display_type):
            for key in (line.analytic_distribution or {}):
                account_ids.update(
                    int(account_id) for account_id in str(key).split(',')
                    if account_id.strip().isdigit()
                )
        if not account_ids and hasattr(self, 'invoice_ids'):
            for move in self.invoice_ids:
                for line in move.invoice_line_ids.filtered(lambda l: not l.display_type):
                    for key in (line.analytic_distribution or {}):
                        account_ids.update(
                            int(account_id) for account_id in str(key).split(',')
                            if account_id.strip().isdigit()
                        )
        return Account.browse(sorted(account_ids))

    def get_hroof_project(self):
        """Project name taken from analytic accounts of the SO / invoice lines, matching PO behavior."""
        self.ensure_one()
        accounts = self._hroof_so_analytic_accounts()
        if accounts:
            client_accounts = accounts.filtered('partner_id')
            if client_accounts:
                accounts = client_accounts
            return ', '.join(acc.get_hroof_translated_name() for acc in accounts)
        if 'project_id' in self._fields and self.project_id:
            return self.project_id.display_name
        return ''
