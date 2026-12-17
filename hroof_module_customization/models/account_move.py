import base64
import re
# from base64 import b64encode

from odoo import _, models, fields, api
from odoo.exceptions import UserError

try:
    from num2words import num2words
except ImportError:  # pragma: no cover - num2words ships with Odoo
    num2words = None


def generate_tlv_hex(*args):
    """to combine all tags with conversion to hex decimal"""
    b_array = bytearray()
    for index, val in enumerate(args):
        b_array.append(index + 1)
        b_array.append(len(val))
        b_array.extend(val.encode('utf-8'))
    return b_array


def generate_tlv_base64(*args):
    tlv_hex = generate_tlv_hex(args)  # true
    return str(base64.b64encode(tlv_hex), "utf-8")


class AccountMove(models.Model):
    _name = "account.move"
    _inherit = ["account.move", "hroof.report.label.mixin", "hroof.report.lang.mixin"]
    einv_amount_sale_total = fields.Monetary(string="Amount sale total", compute="_compute_total", store=True,
                                             help="")
    einv_amount_discount_total = fields.Monetary(string="Amount discount total", compute="_compute_total", store=True,
                                                 help="")
    einv_amount_tax_total = fields.Monetary(string="Amount tax total", compute="_compute_total", store=True, help="")

    # einv_qr = fields.Char(string="Amount tax total", compute="_compute_total", store='True', help="", readonly=True)

    # region odoo standard -------------------------
    einv_sa_delivery_date = fields.Date(string='Delivery Date', default=fields.Date.context_today, copy=False)
    einv_sa_show_delivery_date = fields.Boolean(compute='_compute_einv_show_delivery_date')
    einv_sa_qr_code_str = fields.Char(string='Zatka QR Code', compute='_compute_eniv_qr_code_str')
    einv_sa_confirmation_datetime = fields.Datetime(string='Confirmation Date', readonly=True, copy=False)

    einv_sa_confirmed = fields.Boolean(compute='_compute_einv_sa_confirmation_datetime', store=True)
    due_date = fields.Date(string='Due Date', default=fields.Date.context_today)

    # ------------------------------------------------------------------
    # Delivery Note (إشعار تسليم) Notebook Fields
    # ------------------------------------------------------------------
    hroof_delivery_note_number = fields.Char(
        string="Delivery Note No.",
        copy=False,
        readonly=True,
        index=True,
        help="Sequence number for the Delivery Note (e.g. DN/2026/00012).",
    )
    hroof_delivery_location = fields.Char(
        string="Delivery Location",
        compute='_compute_hroof_delivery_location',
        store=True,
        readonly=False,
        copy=True,
        help="Delivery address / location printed on the Delivery Note.",
    )
    hroof_delivery_contact = fields.Char(
        string="Delivery Contact",
        compute='_compute_hroof_delivery_contact',
        store=True,
        readonly=False,
        copy=True,
        help="Contact person name and phone/mobile printed on the Delivery Note.",
    )
    hroof_delivery_method = fields.Char(
        string="Delivery Method",
        default="Hroof vehicle / Courier",
        readonly=False,
        copy=True,
        help="Delivery method (e.g. Hroof vehicle / Courier).",
    )
    hroof_delivery_packages = fields.Char(
        string="Packages",
        default="1 box",
        readonly=False,
        copy=True,
        help="Package count / packaging info (e.g. 1 box, 3 boxes).",
    )
    hroof_delivery_status = fields.Selection(
        selection=[
            ('full', 'Full · كامل'),
            ('partial', 'Partial · جزئي'),
        ],
        string="Delivery Status",
        default='full',
        readonly=False,
        copy=False,
        help="Delivery status (Full or Partial).",
    )
    hroof_delivery_damage_notes = fields.Text(
        string="Damages / Shortages / Notes",
        copy=False,
        help="Notes, damages or shortages remarks printed on the Delivery Note.",
    )
    hroof_dn_signatory_name = fields.Char(
        string="Delivered By Signatory",
        copy=True,
        help="Name of the person delivering on behalf of Hroof.",
    )

    # ------------------------------------------------------------------
    # Credit Note (إشعار دائن) Fields
    # ------------------------------------------------------------------
    hroof_cn_reason = fields.Text(
        string="Credit Note Reason",
        copy=False,
        help="Editable business reason printed on the HROOF Credit Note PDF "
             "(separate from ZATCA l10n_sa_reason).",
    )
    hroof_cn_settlement_method = fields.Selection(
        selection=[
            ('deduct', 'Deducted from account balance'),
            ('refund', 'Refunded'),
        ],
        string="Settlement of Credit",
        copy=False,
        help="Intended settlement method displayed on the HROOF Credit Note PDF. "
             "Does not create payments or perform reconciliation.",
    )

    @api.depends('partner_shipping_id', 'partner_id')
    def _compute_hroof_delivery_location(self):
        for move in self:
            partner = move.partner_shipping_id or move.partner_id
            if partner:
                if hasattr(partner, 'get_hroof_address'):
                    addr = partner.get_hroof_address()
                    move.hroof_delivery_location = addr or partner.contact_address or partner.city or ''
                else:
                    move.hroof_delivery_location = partner.contact_address or partner.city or ''
            elif not move.hroof_delivery_location:
                move.hroof_delivery_location = ''

    @api.depends('partner_shipping_id', 'partner_id')
    def _compute_hroof_delivery_contact(self):
        for move in self:
            partner = move.partner_shipping_id or move.partner_id
            if partner:
                phone = getattr(partner, 'mobile', False) or getattr(partner, 'phone', False) or ''
                name = partner.name or ''
                if name and phone:
                    move.hroof_delivery_contact = f"{name} · {phone}"
                else:
                    move.hroof_delivery_contact = name or phone or ''
            elif not move.hroof_delivery_contact:
                move.hroof_delivery_contact = ''

    def _hroof_next_delivery_note_number(self):
        """Return the next DN/<current year>/<00001> receipt number."""
        self.ensure_one()
        sequence_model = self.env['ir.sequence'].sudo()
        number = sequence_model.next_by_code('hroof.delivery.note')
        if not number:
            year = fields.Date.context_today(self).strftime('%Y')
            return f"DN/{year}/00001"
        return number

    def _hroof_get_or_create_delivery_note_number(self):
        self.ensure_one()
        if not self.hroof_delivery_note_number and self.move_type in ('out_invoice', 'out_refund'):
            self.hroof_delivery_note_number = self._hroof_next_delivery_note_number()
        return self.hroof_delivery_note_number or ''

    def action_print_hroof_delivery_note_ar(self):
        self.ensure_one()
        self._hroof_get_or_create_delivery_note_number()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_delivery_note', self.HROOF_LANG_AR)

    def action_print_hroof_delivery_note_en(self):
        self.ensure_one()
        self._hroof_get_or_create_delivery_note_number()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_delivery_note', self.HROOF_LANG_EN)

    def get_hroof_dn_reference(self):
        self.ensure_one()
        ref_parts = []
        if self.invoice_origin:
            ref_parts.append(self.invoice_origin)
        if self.ref and self.ref not in ref_parts:
            ref_parts.append(self.ref)
        if not ref_parts and self.name:
            ref_parts.append(self.name)
        joined = ' / '.join(ref_parts)
        return f"[{joined}]" if joined else "—"

    def get_hroof_dn_contact(self):
        self.ensure_one()
        if self.hroof_delivery_contact:
            return self.hroof_delivery_contact
        partner = self.partner_shipping_id or self.partner_id
        if not partner:
            return '—'
        phone = getattr(partner, 'mobile', False) or getattr(partner, 'phone', False) or ''
        if partner.name and phone:
            return f"{partner.name} · {phone}"
        return partner.name or phone or '—'

    def get_hroof_dn_location(self):
        self.ensure_one()
        if self.hroof_delivery_location:
            return self.hroof_delivery_location
        partner = self.partner_shipping_id or self.partner_id
        if not partner:
            return '—'
        if hasattr(partner, 'get_hroof_address'):
            addr = partner.get_hroof_address()
            if addr:
                return addr
        return getattr(partner, 'contact_address', False) or partner.city or '—'

    @api.model_create_multi
    def create(self, vals_list):
        moves = super().create(vals_list)
        for move in moves:
            if move.move_type in ('out_invoice', 'out_refund') and not move.hroof_delivery_note_number:
                move.hroof_delivery_note_number = move._hroof_next_delivery_note_number()
        return moves

    # Print methods for HROOF reports with specific languages
    def action_print_hroof_invoice_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_tax_invoice', self.HROOF_LANG_AR)

    def action_print_hroof_invoice_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_tax_invoice', self.HROOF_LANG_EN)

    def action_print_hroof_credit_note_ar(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_credit_note', self.HROOF_LANG_AR)

    def action_print_hroof_credit_note_en(self):
        self.ensure_one()
        return self._hroof_print(
            'hroof_module_customization.action_hroof_credit_note', self.HROOF_LANG_EN)

    _HROOF_AR_CURRENCY = {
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
    _HROOF_EN_CURRENCY = {
        'SAR': ('SR', 'Saudi Riyals', 'halalas'),
        'AED': ('AED', 'UAE Dirhams', 'fils'),
        'USD': ('USD', 'US Dollars', 'cents'),
        'EUR': ('EUR', 'Euros', 'cents'),
    }

    def get_hroof_cn_qr_code(self):
        """Return the ZATCA QR code payload for the Credit Note.

        Prefers Odoo 19's official ``l10n_sa_qr_code_str`` when populated,
        falling back to ``einv_sa_qr_code_str`` for consistency with existing
        HROOF invoices. Never fabricates a QR code.
        """
        self.ensure_one()
        qr_val = False
        if 'l10n_sa_qr_code_str' in self._fields:
            try:
                qr_val = self.l10n_sa_qr_code_str
            except Exception:
                qr_val = False
        return qr_val or self.einv_sa_qr_code_str or False

    def get_hroof_cn_currency_short(self, lang='en'):
        self.ensure_one()
        code = self.currency_id.name
        if (lang or '').startswith('ar'):
            return self._HROOF_AR_CURRENCY.get(code, (self.currency_id.symbol or code,))[0]
        return self._HROOF_EN_CURRENCY.get(code, (self.currency_id.symbol or code,))[0]

    def get_hroof_cn_currency_full_ar(self):
        self.ensure_one()
        code = self.currency_id.name
        return self._HROOF_AR_CURRENCY.get(code, (self.currency_id.symbol, self.currency_id.full_name or code, ''))[1]

    def get_hroof_amount_in_words(self, amount=None, lang='en'):
        """Reusable bilingual amount-in-words helper using num2words."""
        self.ensure_one()
        if num2words is None:
            return ''
        currency = self.currency_id
        val = abs(self.amount_total if amount is None else (amount or 0.0))
        digits = currency.decimal_places if currency else 2
        scale = 10 ** digits
        total_minor = int(round(val * scale))
        integer, fraction = divmod(total_minor, scale)

        if (lang or '').startswith('ar'):
            names = self._HROOF_AR_CURRENCY.get(
                currency.name, (currency.symbol, currency.full_name or currency.name, ''))
            ar_int = re.sub(r'(^|\s)و\s+', r'\1و', re.sub(r'\s+', ' ', num2words(integer, lang='ar')).strip())
            text = f'فقط {ar_int} {names[1]}'
            if fraction:
                ar_frac = re.sub(r'(^|\s)و\s+', r'\1و', re.sub(r'\s+', ' ', num2words(fraction, lang='ar')).strip())
                text += f' و{ar_frac} {names[2] or ""}'
            return re.sub(r'\s+', ' ', text + ' لا غير').strip()

        names = self._HROOF_EN_CURRENCY.get(
            currency.name, (currency.name, currency.full_name or currency.name, 'cents'))
        en_int = re.sub(r'\s+', ' ', num2words(integer, lang='en').replace(',', '')).strip()
        text = f'{en_int} {names[1]}'
        if fraction:
            en_frac = re.sub(r'\s+', ' ', num2words(fraction, lang='en').replace(',', '')).strip().lower()
            text += f' and {en_frac} {names[2]}'
        text += ' only'
        return text[:1].upper() + text[1:]

    def get_hroof_invoice_payment_summary(self):
        """Return invoice totals, reconciled payment lines, and amount due in invoice currency.

        Uses Odoo's ``_get_all_reconciled_invoice_partials()`` (backed by
        ``account.partial.reconcile``) so that:
        - Only payments / credit notes actually reconciled with this invoice are included.
        - A single payment split across multiple invoices contributes only the amount
          reconciled against this specific invoice.
        - Exchange difference journal items (``is_exchange``) are excluded.
        - Multi-installment partials belonging to the same counterpart move and date
          are aggregated without duplication.
        - Draft invoices report ``amount_total`` as ``amount_due`` (since Odoo's
          ``amount_residual`` is 0.0 prior to posting).
        """
        self.ensure_one()
        currency = self.currency_id
        amount_untaxed = currency.round(self.amount_untaxed)
        amount_tax = currency.round(self.amount_tax)
        amount_total = currency.round(self.amount_total)
        amount_due = currency.round(self.amount_residual) if self.state == 'posted' else amount_total

        grouped = {}
        if (
            self.state == 'posted'
            and self.is_invoice(include_receipts=True)
            and self.payment_state != 'invoicing_legacy'
        ):
            reconciled_partials = self.sudo()._get_all_reconciled_invoice_partials() or []
            for partial in reconciled_partials:
                if partial.get('is_exchange'):
                    continue
                amount = partial.get('amount') or 0.0
                if currency.is_zero(amount):
                    continue
                counterpart_line = partial['aml']
                counterpart_move = counterpart_line.move_id
                is_refund = counterpart_move.move_type in ('in_refund', 'out_refund')
                pay_date = counterpart_line.date
                key = (counterpart_move.id, pay_date, is_refund)
                if key not in grouped:
                    grouped[key] = {
                        'move_id': counterpart_move.id,
                        'date': pay_date,
                        'is_refund': is_refund,
                        'amount': 0.0,
                    }
                grouped[key]['amount'] += amount

        payments = []
        for item in sorted(grouped.values(), key=lambda p: (p['date'] or fields.Date.today(), p['move_id'])):
            rounded_amount = currency.round(item['amount'])
            if currency.is_zero(rounded_amount):
                continue
            date_str = item['date'].strftime('%Y-%m-%d') if item['date'] else ''
            prefix = self.env._('Reversed on') if item['is_refund'] else self.env._('Paid on')
            label = f"{prefix} {date_str}".strip()
            payments.append({
                'move_id': item['move_id'],
                'date': item['date'],
                'date_str': date_str,
                'is_refund': item['is_refund'],
                'prefix': prefix,
                'label': label,
                'amount': rounded_amount,
            })

        return {
            'amount_untaxed': amount_untaxed,
            'amount_tax': amount_tax,
            'amount_total': amount_total,
            'payments': payments,
            'total_settled': currency.round(sum(p['amount'] for p in payments)),
            'amount_due': amount_due,
        }

    def get_hroof_buyer_cr(self):
        """Return the Commercial Registration Number for the buyer.
        Checks Saudi localization fields (scheme == 'CRN' and identification number)
        on partner and commercial partner, then standard company_registry.
        """
        self.ensure_one()
        partner = self.partner_id
        if not partner:
            return False
        commercial = partner.commercial_partner_id or partner
        for p in (partner, commercial):
            if getattr(p, 'l10n_sa_edi_additional_identification_scheme', False) == 'CRN' and getattr(p, 'l10n_sa_edi_additional_identification_number', False):
                return p.l10n_sa_edi_additional_identification_number
        for p in (partner, commercial):
            number = getattr(p, 'l10n_sa_edi_additional_identification_number', False)
            if number:
                return number
            if getattr(p, 'company_registry', False):
                return p.company_registry
        return False

    def get_hroof_seller_cr(self):
        """Return the Commercial Registration Number for the seller (company)."""
        self.ensure_one()
        company = self.company_id
        if not company:
            return False
        for p in (company.partner_id, company):
            if getattr(p, 'l10n_sa_edi_additional_identification_scheme', False) == 'CRN' and getattr(p, 'l10n_sa_edi_additional_identification_number', False):
                return p.l10n_sa_edi_additional_identification_number
            if getattr(p, 'company_registry', False):
                return p.company_registry
        return False

    def _compute_einv_sa_confirmation_datetime(self):
        for move in self:
            move.einv_sa_confirmed = False
            if not move.einv_sa_confirmation_datetime and move.state == 'posted' \
                    and move.move_type in ('out_invoice', 'out_refund'):
                move.einv_sa_confirmed = True
                move.einv_sa_confirmation_datetime = move.write_date or fields.Datetime.now()

    @api.depends('country_code', 'move_type')
    def _compute_einv_show_delivery_date(self):
        for move in self:
            # move.einv_sa_show_delivery_date = False
            move.einv_sa_show_delivery_date = move.country_code == 'SA' and move.move_type in (
                'out_invoice', 'out_refund')

    @api.depends('amount_total', 'amount_untaxed', 'einv_sa_confirmation_datetime', 'company_id', 'company_id.vat')
    def _compute_eniv_qr_code_str(self):
        """ Generate the qr code for Saudi e-invoicing. Specs are available at the following link at page 23
        https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20210528_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vShared.pdf
        https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/QRCodeCreation.pdf
        """

        def get_qr_encoding(tag, field):
            company_name_byte_array = field.encode('UTF-8')
            company_name_tag_encoding = tag.to_bytes(length=1, byteorder='big')
            company_name_length_encoding = len(company_name_byte_array).to_bytes(length=1, byteorder='big')
            return company_name_tag_encoding + company_name_length_encoding + company_name_byte_array

        for record in self:
            qr_code_str = ''
            if record.einv_sa_confirmation_datetime and record.company_id.vat:
                seller_name_enc = get_qr_encoding(1, record.company_id.display_name)
                company_vat_enc = get_qr_encoding(2, record.company_id.vat)
                time_sa = fields.Datetime.context_timestamp(self.with_context(tz='Asia/Riyadh'),
                                                            record.einv_sa_confirmation_datetime)
                timestamp_enc = get_qr_encoding(3, time_sa.isoformat())
                invoice_total_enc = get_qr_encoding(4, str(record.amount_total))
                total_vat_enc = get_qr_encoding(5, str(record.currency_id.round(
                    record.amount_total - record.amount_untaxed)))

                str_to_encode = seller_name_enc + company_vat_enc + timestamp_enc + invoice_total_enc + total_vat_enc
                qr_code_str = base64.b64encode(str_to_encode).decode('UTF-8')
            record.einv_sa_qr_code_str = qr_code_str

    def _post(self, soft=True):
        res = super()._post(soft)
        for record in self:
            if record.country_code == 'SA' and record.move_type in ('out_invoice', 'out_refund'):
                if not record.einv_sa_delivery_date:
                    raise UserError(_('Delivery Date cannot be empty'))
                if record.einv_sa_delivery_date < record.invoice_date:
                    raise UserError(_('Delivery Date cannot be before Invoice Date'))
                record.write({
                    'einv_sa_confirmation_datetime': fields.Datetime.now()
                })
            if record.move_type in ('out_invoice', 'out_refund') and not record.hroof_delivery_note_number:
                record.hroof_delivery_note_number = record._hroof_next_delivery_note_number()
        return res

    @api.depends('invoice_line_ids', 'amount_total')
    def _compute_total(self):
        for r in self:
            r.einv_amount_sale_total = r.amount_untaxed + sum(line.einv_amount_discount for line in r.invoice_line_ids)
            r.einv_amount_discount_total = sum(line.einv_amount_discount for line in r.invoice_line_ids)
            r.einv_amount_tax_total = sum(line.einv_amount_tax for line in r.invoice_line_ids)


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    einv_amount_discount = fields.Monetary(string="Amount discount", compute="_compute_amount_discount", store=True,
                                           help="")
    einv_amount_tax = fields.Monetary(string="Amount tax", compute="_compute_amount_tax", store=True, help="")

    hroof_dn_ordered_qty = fields.Float(
        string="Ordered Qty",
        digits='Product Unit of Measure',
        compute='_compute_hroof_dn_ordered_qty',
        store=True,
        readonly=False,
        copy=True,
        help="Quantity ordered by customer (from sales order or manual).",
    )
    hroof_dn_delivered_qty = fields.Float(
        string="Delivered Qty",
        digits='Product Unit of Measure',
        compute='_compute_hroof_dn_delivered_qty',
        store=True,
        readonly=False,
        copy=True,
        help="Quantity delivered to customer (from invoice quantity or manual).",
    )
    hroof_dn_notes = fields.Char(
        string="Delivery Note Remarks",
        compute='_compute_hroof_dn_notes',
        store=True,
        readonly=False,
        copy=True,
        help="Optional line remarks on the delivery note (e.g. '50 to follow / 50 تُسلَّم لاحقاً').",
    )

    @api.depends('sale_line_ids', 'sale_line_ids.product_uom_qty', 'quantity')
    def _compute_hroof_dn_ordered_qty(self):
        for line in self:
            if line.sale_line_ids:
                line.hroof_dn_ordered_qty = sum(line.sale_line_ids.mapped('product_uom_qty'))
            elif not line.hroof_dn_ordered_qty:
                line.hroof_dn_ordered_qty = line.quantity

    @api.depends('sale_line_ids', 'sale_line_ids.qty_delivered', 'quantity')
    def _compute_hroof_dn_delivered_qty(self):
        for line in self:
            delivered = False
            if line.sale_line_ids:
                delivered = sum(line.sale_line_ids.mapped('qty_delivered'))
            if delivered is not False:
                line.hroof_dn_delivered_qty = delivered
            elif not line.hroof_dn_delivered_qty:
                line.hroof_dn_delivered_qty = line.quantity

    @api.depends('hroof_dn_ordered_qty', 'hroof_dn_delivered_qty')
    def _compute_hroof_dn_notes(self):
        for line in self:
            deliv = line.hroof_dn_delivered_qty if (line.hroof_dn_delivered_qty is not False and line.hroof_dn_delivered_qty > 0) else line.quantity
            if line.hroof_dn_ordered_qty and line.hroof_dn_ordered_qty > deliv:
                diff = line.hroof_dn_ordered_qty - deliv
                diff_str = f"{int(diff):,}" if diff.is_integer() else f"{diff:,.2f}"
                line.hroof_dn_notes = f"{diff_str} to follow / {diff_str} تُسلَّم لاحقاً"
            elif not line.hroof_dn_notes:
                line.hroof_dn_notes = False

    def get_hroof_dn_uom_label(self):
        self.ensure_one()
        is_ar = self.env.context.get('lang', '').startswith('ar')
        uom_name = (self.product_uom_id.name or '').strip()
        lower_uom = uom_name.lower()
        if not is_ar:
            if lower_uom in ('units', 'unit', 'pc', 'pcs', 'قطعة', 'قطعة pc'):
                return "Pc"
            elif lower_uom in ('hours', 'hour', 'hr', 'hrs', 'ساعة', 'ساعة hr'):
                return "Hr"
            elif lower_uom in ('days', 'day', 'يوم', 'يوم day'):
                return "Day"
            elif lower_uom in ('kg', 'kgs', 'كيلو', 'كيلوجرام', 'كجم', 'كجم kg'):
                return "Kg"
            elif lower_uom in ('m', 'meter', 'meters', 'متر', 'متر m'):
                return "M"
            return uom_name or "Pc"
        else:
            if lower_uom in ('units', 'unit', 'pc', 'pcs', 'قطعة', 'قطعة pc'):
                return "قطعة Pc"
            elif lower_uom in ('hours', 'hour', 'hr', 'hrs', 'ساعة'):
                return "ساعة Hr"
            elif lower_uom in ('days', 'day', 'يوم'):
                return "يوم Day"
            elif lower_uom in ('kg', 'kgs', 'كيلو', 'كيلوجرام'):
                return "كجم Kg"
            elif lower_uom in ('m', 'meter', 'meters', 'متر'):
                return "متر M"
            return uom_name or "قطعة Pc"

    @api.depends('discount', 'quantity', 'price_unit')
    def _compute_amount_discount(self):
        for r in self:
            r.einv_amount_discount = r.quantity * r.price_unit * (r.discount / 100)

    @api.depends('tax_ids', 'discount', 'quantity', 'price_unit')
    def _compute_amount_tax(self):
        for r in self:
            r.einv_amount_tax = sum(r.price_subtotal * (tax.amount / 100) for tax in r.tax_ids)
