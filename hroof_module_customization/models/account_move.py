import base64
# from base64 import b64encode

from odoo import _, models, fields, api
from odoo.exceptions import UserError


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
    # Delivery Note (إشعار تسليم) & Stock Picking Connection
    # ------------------------------------------------------------------
    hroof_picking_ids = fields.Many2many(
        'stock.picking',
        string="Connected Deliveries",
        compute='_compute_hroof_picking_ids',
        help="All delivery orders connected to this invoice via sales orders.",
    )
    hroof_picking_id = fields.Many2one(
        'stock.picking',
        string="Delivery Order",
        compute='_compute_hroof_picking_id',
        store=True,
        readonly=False,
        copy=False,
        help="Primary delivery order connected with this invoice.",
    )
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
        compute='_compute_hroof_delivery_method',
        store=True,
        readonly=False,
        copy=True,
        help="Delivery method (e.g. Hroof vehicle / Courier).",
    )
    hroof_delivery_packages = fields.Char(
        string="Packages",
        compute='_compute_hroof_delivery_packages',
        store=True,
        readonly=False,
        copy=True,
        help="Package count / packaging info (e.g. 3 boxes).",
    )
    hroof_delivery_status = fields.Selection(
        selection=[
            ('full', 'Full · كامل'),
            ('partial', 'Partial · جزئي'),
        ],
        string="Delivery Status",
        compute='_compute_hroof_delivery_status',
        store=True,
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

    @api.depends('invoice_line_ids.sale_line_ids.order_id.picking_ids')
    def _compute_hroof_picking_ids(self):
        for move in self:
            sale_orders = move.invoice_line_ids.sale_line_ids.order_id
            if sale_orders:
                pickings = sale_orders.picking_ids.filtered(
                    lambda p: p.picking_type_code == 'outgoing' and p.state != 'cancel'
                )
                move.hroof_picking_ids = pickings
            else:
                move.hroof_picking_ids = self.env['stock.picking']

    @api.depends('hroof_picking_ids', 'hroof_picking_ids.state')
    def _compute_hroof_picking_id(self):
        for move in self:
            if not move.hroof_picking_id or move.hroof_picking_id not in move.hroof_picking_ids:
                done = move.hroof_picking_ids.filtered(lambda p: p.state == 'done')
                if done:
                    move.hroof_picking_id = done[-1]
                elif move.hroof_picking_ids:
                    move.hroof_picking_id = move.hroof_picking_ids[-1]
                else:
                    move.hroof_picking_id = False

    @api.depends('hroof_picking_id', 'hroof_picking_id.partner_id', 'partner_shipping_id', 'partner_id')
    def _compute_hroof_delivery_location(self):
        for move in self:
            partner = False
            if move.hroof_picking_id and move.hroof_picking_id.partner_id:
                partner = move.hroof_picking_id.partner_id
            elif move.partner_shipping_id:
                partner = move.partner_shipping_id
            elif move.partner_id:
                partner = move.partner_id

            if partner:
                if hasattr(partner, 'get_hroof_address'):
                    addr = partner.get_hroof_address()
                    move.hroof_delivery_location = addr or partner.contact_address or partner.city or ''
                else:
                    move.hroof_delivery_location = partner.contact_address or partner.city or ''
            elif not move.hroof_delivery_location:
                move.hroof_delivery_location = ''

    @api.depends('hroof_picking_id', 'hroof_picking_id.partner_id', 'partner_shipping_id', 'partner_id')
    def _compute_hroof_delivery_contact(self):
        for move in self:
            partner = False
            if move.hroof_picking_id and move.hroof_picking_id.partner_id:
                partner = move.hroof_picking_id.partner_id
            elif move.partner_shipping_id:
                partner = move.partner_shipping_id
            elif move.partner_id:
                partner = move.partner_id

            if partner:
                phone = getattr(partner, 'mobile', False) or getattr(partner, 'phone', False) or ''
                name = partner.name or ''
                if name and phone:
                    move.hroof_delivery_contact = f"{name} · {phone}"
                else:
                    move.hroof_delivery_contact = name or phone or ''
            elif not move.hroof_delivery_contact:
                move.hroof_delivery_contact = ''

    @api.depends('hroof_picking_id', 'hroof_picking_id.picking_type_id')
    def _compute_hroof_delivery_method(self):
        for move in self:
            method = False
            if move.hroof_picking_id:
                if getattr(move.hroof_picking_id, 'carrier_id', False):
                    method = move.hroof_picking_id.carrier_id.name
                elif move.hroof_picking_id.picking_type_id:
                    method = move.hroof_picking_id.picking_type_id.name
            if method:
                move.hroof_delivery_method = method
            elif not move.hroof_delivery_method:
                move.hroof_delivery_method = "Hroof vehicle / Courier"

    @api.depends('hroof_picking_id')
    def _compute_hroof_delivery_packages(self):
        for move in self:
            packages = False
            if move.hroof_picking_id:
                picking = move.hroof_picking_id
                pack_ids = picking.move_line_ids.mapped('result_package_id') if hasattr(picking, 'move_line_ids') else []
                if pack_ids:
                    count = len(pack_ids)
                    packages = f"{count} {'box' if count == 1 else 'boxes'}"
                elif getattr(picking, 'carrier_tracking_ref', False):
                    packages = f"Tracking: {picking.carrier_tracking_ref}"
            if packages:
                move.hroof_delivery_packages = packages
            elif not move.hroof_delivery_packages:
                move.hroof_delivery_packages = "1 box"

    @api.depends('hroof_picking_id', 'hroof_picking_id.state', 'hroof_picking_id.backorder_ids',
                 'invoice_line_ids.hroof_dn_delivered_qty', 'invoice_line_ids.hroof_dn_ordered_qty')
    def _compute_hroof_delivery_status(self):
        for move in self:
            product_lines = move.invoice_line_ids.filtered(lambda l: l.display_type == 'product')
            if move.hroof_picking_id:
                if move.hroof_picking_id.backorder_ids or any(
                    (l.hroof_dn_ordered_qty and l.hroof_dn_delivered_qty and l.hroof_dn_ordered_qty > l.hroof_dn_delivered_qty)
                    for l in product_lines
                ):
                    move.hroof_delivery_status = 'partial'
                else:
                    move.hroof_delivery_status = 'full'
            else:
                if any(
                    (l.hroof_dn_ordered_qty and l.hroof_dn_delivered_qty and l.hroof_dn_ordered_qty > l.hroof_dn_delivered_qty)
                    for l in product_lines
                ):
                    move.hroof_delivery_status = 'partial'
                else:
                    move.hroof_delivery_status = 'full'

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
        elif self.ref:
            ref_parts.append(self.ref)

        if self.hroof_picking_id and self.hroof_picking_id.name:
            if self.hroof_picking_id.name not in ref_parts:
                ref_parts.append(self.hroof_picking_id.name)
        elif self.ref and self.ref not in ref_parts:
            ref_parts.append(self.ref)

        if not ref_parts and self.name:
            ref_parts.append(self.name)
        joined = ' / '.join(ref_parts)
        return f"[{joined}]" if joined else "—"

    def get_hroof_dn_contact(self):
        self.ensure_one()
        if self.hroof_delivery_contact:
            return self.hroof_delivery_contact
        partner = (self.hroof_picking_id and self.hroof_picking_id.partner_id) or self.partner_shipping_id or self.partner_id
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
        partner = (self.hroof_picking_id and self.hroof_picking_id.partner_id) or self.partner_shipping_id or self.partner_id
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
        help="Quantity delivered to customer (from linked stock picking or invoice quantity).",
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

    @api.depends('move_id.hroof_picking_id', 'move_id.hroof_picking_id.state', 'sale_line_ids', 'sale_line_ids.qty_delivered', 'quantity')
    def _compute_hroof_dn_delivered_qty(self):
        for line in self:
            delivered = False
            picking = line.move_id.hroof_picking_id
            if picking and line.product_id:
                matching_moves = picking.move_ids.filtered(lambda m: m.product_id == line.product_id and m.state != 'cancel')
                if matching_moves:
                    delivered = sum(matching_moves.mapped('quantity'))
            if delivered is False and line.sale_line_ids:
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
        uom_name = (self.product_uom_id.name or '').strip()
        lower_uom = uom_name.lower()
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
