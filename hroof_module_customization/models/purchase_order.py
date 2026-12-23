from dateutil.relativedelta import relativedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = ['purchase.order', 'hroof.report.label.mixin', 'hroof.report.lang.mixin']

    service_start_date = fields.Date(string="Service Start Date", copy=False, tracking=True)
    service_end_date = fields.Date(string="Service End Date", copy=False, tracking=True)
    supplier_quotation_number = fields.Char(string="Supplier Quotation Number", copy=True, tracking=True)

    # ------------------------------------------------------------------
    # Works receipt voucher (سند استلام أعمال)
    # ------------------------------------------------------------------
    work_receipt_number = fields.Char(
        string="Work Receipt No.", copy=False, readonly=True, index=True)
    work_receipt_date = fields.Date(
        string="Work Receipt Date", copy=False, default=fields.Date.context_today)
    actual_delivery_date = fields.Date(string="Actual Delivery Date", copy=False)
    delivery_method_location = fields.Char(string="Delivery Method / Location", copy=False)
    receipt_attachment_ids = fields.Many2many(
        'ir.attachment',
        'purchase_order_hroof_receipt_attachment_rel',
        'purchase_order_id',
        'attachment_id',
        string="Receipt Attachments",
    )
    receipt_acceptance_type = fields.Selection(
        selection=[
            ('final', 'Final acceptance'),
            ('conditional', 'Conditional acceptance'),
        ],
        string="Acceptance Type",
        default='final',
        copy=False,
    )
    receipt_acceptance_notes = fields.Text(string="Acceptance Notes", copy=False)

    @api.constrains('service_start_date', 'service_end_date')
    def _check_service_dates(self):
        for order in self:
            if (order.service_start_date and order.service_end_date
                    and order.service_end_date < order.service_start_date):
                raise ValidationError(_("Service End Date cannot be before Service Start Date."))

    @api.model_create_multi
    def create(self, vals_list):
        orders = super().create(vals_list)
        for order in orders:
            if not order.work_receipt_number:
                order.work_receipt_number = order._hroof_next_receipt_number()
        return orders

    def _hroof_next_receipt_number(self):
        """Return the next WR/<current year>/<00001> receipt number."""
        self.ensure_one()
        sequence_model = self.env['ir.sequence'].sudo()
        number = sequence_model.next_by_code('hroof.work.receipt')
        if number:
            return number
        # Safety net: the data file creates the sequence, but never fail a PO
        # creation if it was removed by mistake.
        sequence_model.create({
            'name': 'HROOF Work Receipt Number',
            'code': 'hroof.work.receipt',
            'prefix': 'WR/%(year)s/',
            'padding': 5,
            'number_next': 1,
            'number_increment': 1,
            'implementation': 'no_gap',
            'company_id': False,
            'use_date_range': False,
        })
        return sequence_model.next_by_code('hroof.work.receipt')

    def _hroof_receipt_analytic_accounts(self):
        """Analytic accounts carried by the PO lines (one voucher per order)."""
        self.ensure_one()
        Account = self.env['account.analytic.account']
        account_ids = set()
        for line in self.order_line.filtered(lambda l: not l.display_type):
            for key in (line.analytic_distribution or {}):
                account_ids.update(
                    int(account_id) for account_id in str(key).split(',')
                    if account_id.strip().isdigit()
                )
        return Account.browse(sorted(account_ids))

    def get_hroof_receipt_project(self):
        """Project name taken from the analytic account of the PO lines.

        When several analytic accounts are distributed on the order, prefer the
        ones linked to a customer: those carry the real project name, while the
        generic internal accounts (e.g. "Project", "Finance") have no partner.
        """
        self.ensure_one()
        accounts = self._hroof_receipt_analytic_accounts()
        client_accounts = accounts.filtered('partner_id')
        if client_accounts:
            accounts = client_accounts
        return ', '.join(acc.get_hroof_translated_name() for acc in accounts)

    def get_hroof_receipt_client(self):
        """Customer recorded on the analytic account (the voucher's first party)."""
        self.ensure_one()
        accounts = self._hroof_receipt_analytic_accounts()
        return accounts.filtered('partner_id').mapped('partner_id')[:1]

    def get_hroof_receipt_client_name(self):
        self.ensure_one()
        return self.get_hroof_receipt_client().display_name or ''

    def get_hroof_receipt_attachments_label(self):
        self.ensure_one()
        return ', '.join(name for name in self.receipt_attachment_ids.mapped('name') if name)

    def get_hroof_receipt_attachments(self):
        self.ensure_one()
        return self.receipt_attachment_ids

    def get_hroof_receipt_clauses(self):
        """The acceptance clauses printed on the works receipt voucher."""
        self.ensure_one()
        return [
            {
                'number': 1,
                'text': self.env._(
                    "The First Party (Client) acknowledges receipt of the works "
                    "listed in the table above and their conformity with the scope "
                    "of work stated in the purchase order / contract referred to in "
                    "this voucher."
                ),
            },
            {
                'number': 2,
                'text': self.env._("This voucher constitutes:"),
                'options': [
                    {
                        'value': 'final',
                        'text': self.env._("Final acceptance of the works."),
                    },
                    {
                        'value': 'conditional',
                        'text': self.env._(
                            "Conditional acceptance subject to the notes recorded "
                            "below, to be addressed by the Second Party within (10) "
                            "working days from the signature date."
                        ),
                    },
                ],
            },
            {
                'number': 3,
                'text': self.env._(
                    "The signature of this voucher as a final acceptance authorises "
                    "the Second Party to issue the invoice due for the delivered works."
                ),
            },
            {
                'number': 4,
                'text': self.env._(
                    "If the First Party does not submit its notes in writing within "
                    "(5) working days from the delivery date, the works shall be "
                    "deemed finally accepted."
                ),
            },
        ]

    # Print methods for HROOF reports with specific languages
    def action_print_hroof_po_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_po', self.HROOF_LANG_AR)

    def action_print_hroof_po_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_po', self.HROOF_LANG_EN)

    def action_print_hroof_receipt_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_work_receipt', self.HROOF_LANG_AR)

    def action_print_hroof_receipt_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_work_receipt', self.HROOF_LANG_EN)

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

    def get_hroof_po_terms(self):
        """Return the purchase-order terms as rows of (heading, body) pairs.

        The English strings are the translation keys; ``self.env._`` returns
        the Arabic version when the report is rendered in Arabic.  The terms
        are paired two per row to keep the two-column report layout.
        """
        terms = [
            (self.env._("1. Definitions"), self.env._("\"Hroof\" means the buyer named in this Purchase Order (\"PO\"). \"Supplier\" means the party named as supplier. \"Services\" means the services and deliverables described in the PO.")),
            (self.env._("2. Acceptance"), self.env._("These terms govern the PO and prevail over any terms issued by the Supplier. Starting the Services or invoicing against the PO constitutes acceptance. Any change is valid only if agreed by Hroof in writing.")),
            (self.env._("3. Scope and standards"), self.env._("The Supplier shall perform the Services with professional skill and care, in line with the PO, the agreed brief and all laws and regulations applicable in the Kingdom of Saudi Arabia.")),
            (self.env._("4. Delivery and timelines"), self.env._("Dates stated in the PO are binding. The Supplier shall notify Hroof at once of any expected delay. If the Supplier fails to deliver on time, Hroof may cancel the affected Services without liability.")),
            (self.env._("5. Review and acceptance"), self.env._("Hroof may review all deliverables and reject any that do not meet the PO or the brief. The Supplier shall correct them promptly at no extra cost. Payment alone does not constitute acceptance.")),
            (self.env._("6. Price"), self.env._("Prices in the PO are fixed and include all costs and expenses unless the PO states otherwise. Additional work is payable only if Hroof approves it in writing before it starts.")),
            (self.env._("7. Invoicing and payment"), self.env._("The Supplier shall issue a valid tax invoice that quotes the PO number. Hroof shall pay undisputed amounts according to the payment terms stated in the PO. VAT applies at the prevailing rate.")),
            (self.env._("8. Intellectual property"), self.env._("On payment, all rights in the deliverables created under the PO pass to Hroof. The Supplier warrants that the deliverables are original, infringe no third-party rights, and that it holds every licence and release required.")),
            (self.env._("9. Confidentiality"), self.env._("The Supplier shall keep confidential all information about Hroof and its clients and use it only to perform the Services. The Supplier shall not publish or showcase the work without Hroof’s written consent.")),
            (self.env._("10. Subcontracting"), self.env._("The Supplier shall not assign or subcontract the PO without Hroof’s prior written consent, and remains fully responsible for the work of its subcontractors.")),
            (self.env._("11. Cancellation"), self.env._("Hroof may cancel all or part of the PO by written notice. Hroof shall pay for Services properly performed up to the cancellation date. No other compensation is due.")),
            (self.env._("12. Liability and indemnity"), self.env._("The Supplier shall indemnify Hroof against losses, claims and costs arising from the Supplier’s breach of the PO, its negligence, or any infringement of third-party rights.")),
            (self.env._("13. Independent contractor"), self.env._("The Supplier acts as an independent contractor. Nothing in the PO creates employment, agency or partnership. The Supplier is responsible for its own staff, taxes and insurance.")),
            (self.env._("14. Governing law and disputes"), self.env._("The PO is governed by the laws of the Kingdom of Saudi Arabia. Disputes not settled amicably within 30 days shall be referred to the competent courts in Riyadh.")),
        ]
        half = (len(terms) + 1) // 2
        left, right = terms[:half], terms[half:]
        return [
            (left[index], right[index] if index < len(right) else None)
            for index in range(len(left))
        ]