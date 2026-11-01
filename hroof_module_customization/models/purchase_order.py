from dateutil.relativedelta import relativedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = ['purchase.order', 'hroof.report.label.mixin', 'hroof.report.lang.mixin']

    service_start_date = fields.Date(string="Service Start Date", copy=False, tracking=True)
    service_end_date = fields.Date(string="Service End Date", copy=False, tracking=True)
    supplier_quotation_number = fields.Char(string="Supplier Quotation Number", copy=True, tracking=True)

    @api.constrains('service_start_date', 'service_end_date')
    def _check_service_dates(self):
        for order in self:
            if (order.service_start_date and order.service_end_date
                    and order.service_end_date < order.service_start_date):
                raise ValidationError(_("Service End Date cannot be before Service Start Date."))

    # Print methods for HROOF reports with specific languages
    def action_print_hroof_po_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_po', self.HROOF_LANG_AR)

    def action_print_hroof_po_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_po', self.HROOF_LANG_EN)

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