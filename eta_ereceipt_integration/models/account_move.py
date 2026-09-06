import json
import math
import hashlib
import logging
import requests
import urllib3
import ssl

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

LOGGER = logging.getLogger(__name__)


# --- Custom SSL Adapter for ETA (Allows Legacy Connections) ---
class CustomHttpAdapter(requests.adapters.HTTPAdapter):
    def __init__(self, ssl_context=None, **kwargs):
        self.ssl_context = ssl_context
        super().__init__(**kwargs)

    def init_poolmanager(self, connections, maxsize, block=False):
        self.poolmanager = urllib3.poolmanager.PoolManager(
            num_pools=connections, maxsize=maxsize,
            block=block, ssl_context=self.ssl_context)


def get_legacy_session():
    ctx = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    ctx.options |= 0x4  # OP_LEGACY_SERVER_CONNECT
    session = requests.session()
    session.mount('https://', CustomHttpAdapter(ctx))
    return session


def format_number(num):
    return math.floor(abs(num) * 100000) / 100000


# --- The Main Invoice Engine ---
class AccountMove(models.Model):
    _inherit = 'account.move'

    # --- ETA Fields ---
    ereceipt_uuid = fields.Char(string="e-Receipt UUID", readonly=True, copy=False)
    previous_ereceipt_uuid = fields.Char(string="Previous UUID", compute='_compute_previous_ereceipt_uuid')
    ereceipt_status = fields.Selection([
        ('pending', 'Pending'),
        ('successful', 'Successful'),
        ('failed', 'Failed')
    ], string="e-Receipt Status", default='pending', readonly=True, copy=False)
    submission_uuid = fields.Char(string="Submission ID", readonly=True, copy=False)
    long_uuid = fields.Char(string="Long UUID", readonly=True, copy=False)
    erceipt_url = fields.Char(string="Receipt URL", readonly=True, copy=False)

    erceipt_log_ids = fields.One2many("account.move.ereceipt.log", "order_id", string="Logs")

    # --- Location Resolution ---
    invoice_location_id = fields.Many2one(
        'stock.location', string="Source Location",
        compute='_compute_invoice_location', store=True, readonly=False
    )
    use_default_location = fields.Boolean(compute='_compute_invoice_location', store=True)
    location_code = fields.Many2one('custom.location.line', compute='_compute_location_code', store=True)

    @api.depends('partner_id', 'invoice_line_ids')
    def _compute_invoice_location(self):
        for invoice in self:
            invoice.invoice_location_id = False
            invoice.use_default_location = False

            if invoice.move_type not in ('out_invoice', 'out_refund'):
                continue

            pickings = invoice._get_related_pickings()

            # If it has a related delivery order, use that location
            if pickings:
                invoice.invoice_location_id = pickings[0].location_id
            else:
                # Fallback to the default ETA software endpoint location
                default_line = self.env['custom.location.line'].search([
                    ('company_id', '=', invoice.company_id.id),
                    ('is_default', '=', True)
                ], limit=1)
                if default_line:
                    invoice.invoice_location_id = default_line.location_id
                    invoice.use_default_location = True

    def _get_related_pickings(self):
        sale_orders = self.invoice_line_ids.mapped('sale_line_ids.order_id')
        return sale_orders.mapped('picking_ids').filtered(lambda p: p.state in ['assigned', 'done', 'confirmed'])

    @api.depends('invoice_location_id')
    def _compute_location_code(self):
        for invoice in self:
            if invoice.invoice_location_id:
                custom_loc = self.env['custom.location.line'].search([
                    ('location_id', '=', invoice.invoice_location_id.id),
                    ('company_id', '=', invoice.company_id.id)
                ], limit=1)
                invoice.location_code = custom_loc
            else:
                invoice.location_code = False

    # --- ETA Serialization & Hashing logic ---
    @api.depends('location_code', 'create_date')
    def _compute_previous_ereceipt_uuid(self):
        """ Automatically fetch the UUID of the last submitted invoice from this specific endpoint. """
        for rec in self:
            # 1. Early exit if there is no location or it is the wrong move type
            if not rec.location_code or rec.move_type not in ('out_invoice', 'out_refund'):
                rec.previous_ereceipt_uuid = ''
                continue

            # 2. Safely get the real database ID, or 0 if it is an unsaved draft
            current_id = rec._origin.id if rec._origin else 0

            # 3. Search for the previous invoice
            previous_invoice = self.env['account.move'].search([
                ('id', '!=', current_id),
                ('move_type', 'in', ('out_invoice', 'out_refund')),
                ('location_code', '=', rec.location_code.id),
                ('ereceipt_uuid', '!=', False)
            ], order='create_date desc, id desc', limit=1)

            # 4. Assign the UUID
            rec.previous_ereceipt_uuid = previous_invoice.ereceipt_uuid if previous_invoice else ''

    def _serialize_for_signing(self, eta_inv):
        if not isinstance(eta_inv, dict):
            return json.dumps(str(eta_inv), ensure_ascii=False)

        canonical_str = []
        for key, value in eta_inv.items():
            if not isinstance(value, list):
                canonical_str.append(json.dumps(key, ensure_ascii=False).upper())
                canonical_str.append(self._serialize_for_signing(value))
            else:
                canonical_str.append(json.dumps(key, ensure_ascii=False).upper())
                for elem in value:
                    canonical_str.append(json.dumps(key, ensure_ascii=False).upper())
                    canonical_str.append(self._serialize_for_signing(elem))
        return ''.join(canonical_str)

    def generate_uuid(self, eta_inv):
        serialized_invoice = self._serialize_for_signing(eta_inv)
        return hashlib.sha256(serialized_invoice.encode()).hexdigest()

    # --- Payload Construction ---
    def get_header(self):
        return {
            "dateTimeIssued": self.invoice_date.strftime(
                '%Y-%m-%dT%H:%M:%SZ') if self.invoice_date else self.create_date.strftime('%Y-%m-%dT%H:%M:%SZ'),
            "receiptNumber": self.name,
            "uuid": "",
            "previousUUID": self.previous_ereceipt_uuid,
            "currency": self.currency_id.name,
        }

    def get_document_type(self):
        return {
            "receiptType": 'R' if self.move_type == 'out_refund' else 'S',
            "typeVersion": self.company_id.document_type_version or '1.2',
        }

    def get_seller(self):
        return {
            "rin": self.company_id.vat or "",
            "companyTradeName": self.company_id.name,
            "branchCode": self.location_code.branch_code or '0',
            "branchAddress": {
                "country": self.company_id.country_id.code or "EG",
                "governate": self.company_id.state_id.name or self.company_id.city or "",
                "regionCity": self.company_id.region_city or "",
                "street": self.company_id.street or "",
                "buildingNumber": self.company_id.building_number or "",
                "postalCode": self.company_id.zip or "",
                "floor": self.company_id.floor or "",
                "room": self.company_id.room or "",
                "landmark": self.company_id.landmark or "",
                "additionalInformation": self.company_id.additional_information or ""
            },
            "deviceSerialNumber": self.location_code.location_code or "",
            "activityCode": self.company_id.activity_code or "",
        }

    def get_buyer(self):
        buyer_type = "B" if self.partner_id.is_company else "P"
        return {
            "type": buyer_type,
            "id": self.partner_id.vat if self.partner_id.vat else "",
            "name": self.partner_id.name or "",
            "mobileNumber": self.partner_id.phone or "",
            "paymentNumber": self.name,
        }

    def get_item_data(self):
        data = []
        for line in self.invoice_line_ids.filtered(lambda l: l.display_type == 'product'):
            price_unit_untaxed = line.price_unit / 1.14 if line.tax_ids else line.price_unit
            discount_amount = (line.quantity * price_unit_untaxed) * (line.discount / 100.0) if line.discount else 0.0

            data.append({
                "internalCode": line.product_id.default_code or line.product_id.barcode or "",
                "description": line.product_id.name or line.name,
                "itemType": "EGS",  # Modify if you store GS1 on product
                "itemCode": line.product_id.barcode or "",
                "unitType": "EA",  # Modify based on product UOM
                "quantity": format_number(line.quantity),
                "unitPrice": format_number(price_unit_untaxed),
                "netSale": format_number((line.quantity * price_unit_untaxed) - discount_amount),
                "totalSale": format_number(line.quantity * price_unit_untaxed),
                "total": format_number(line.price_total),
                "commercialDiscountData": [],
                "itemDiscountData": [],
                "taxableItems": [],  # To be extended based on exact Odoo 19 tax breakdown
            })
        return data

    def get_single_document_data(self):
        item_data = self.get_item_data()
        totalSales = sum(d["totalSale"] for d in item_data)
        netAmount = sum(d["netSale"] for d in item_data)

        data = {
            "header": self.get_header(),
            "documentType": self.get_document_type(),
            "seller": self.get_seller(),
            "buyer": self.get_buyer(),
            "itemData": item_data,
            "totalSales": format_number(totalSales),
            "totalCommercialDiscount": 0.0,
            "totalItemsDiscount": 0.0,
            "extraReceiptDiscountData": [],
            "netAmount": format_number(netAmount),
            "feesAmount": 0.0,
            "totalAmount": format_number(self.amount_total),
            "taxTotals": format_number(self.amount_tax),
            "paymentMethod": 'C',  # Defaulted to Cash
        }

        uuid = self.generate_uuid(data)
        data["header"]["uuid"] = uuid
        self.ereceipt_uuid = uuid

        # Odoo 19 Environment commit equivalent (flush)
        self.env.flush_all()
        return data

    # --- Communication with ETA ---
    def send_single_receipt(self):
        self.ensure_one()
        if not self.location_code:
            raise ValidationError(
                _("Missing Location Code mapping. Please map this invoice's location in Accounting Settings."))

        body = {"receipts": [self.get_single_document_data()]}
        access_token = self.company_id.get_access_token()
        api_full_url = f"{self.company_id.get_api_url()}/api/v1.0/receiptsubmissions"

        data_signed = json.dumps(body, ensure_ascii=False).encode('utf-8')

        with get_legacy_session() as s:
            response = s.post(
                api_full_url,
                data=data_signed,
                headers={
                    "Content-type": "application/json",
                    "cache-control": "no-cache",
                    'Authorization': f'Bearer {access_token}'
                }
            )

            if response.status_code in [200, 201, 202]:
                response_data = response.json()
                self.submission_uuid = response_data.get("submissionId", False)

                for d in response_data.get('acceptedDocuments', []):
                    if d.get('uuid') == self.ereceipt_uuid:
                        self.ereceipt_status = 'successful'
                        self.long_uuid = d.get('longId')

                for r in response_data.get('rejectedDocuments', []):
                    if r.get("uuid") == self.ereceipt_uuid:
                        self.ereceipt_status = 'failed'
                        self.env['account.move.ereceipt.log'].create({
                            'description': str(r.get("error", "Rejected by ETA")),
                            'order_id': self.id,
                        })
            else:
                self.ereceipt_status = 'failed'
                self.env['account.move.ereceipt.log'].create({
                    'description': f"HTTP {response.status_code}: {response.text}",
                    'order_id': self.id,
                })

    def send_eta_erecipt(self):
        for inv in self:
            if inv.move_type in ("out_invoice", "out_refund"):
                inv.send_single_receipt()
        return True

    def action_post(self):
        # 1. Standard Odoo posting happens here
        res = super().action_post()

        # 2. Generate the UUID immediately after posting
        for rec in self:
            if rec.move_type in ('out_invoice', 'out_refund') and not rec.ereceipt_uuid and not rec.partner_id.is_company :
                try:
                    # Build the dictionary payload
                    doc_data = rec.get_single_document_data()

                    # Generate and assign the UUID
                    rec.ereceipt_uuid = rec.generate_uuid(doc_data)

                except Exception as e:
                    # If data is missing, log it but don't block the invoice from posting
                    LOGGER.error(f"Could not generate ETA UUID for {rec.name}: {str(e)}")

        return res


# --- Error Logging Model ---
class InvoiceReceiptLog(models.Model):
    _name = 'account.move.ereceipt.log'
    _description = 'ETA e-Receipt Log'
    _order = 'id desc'

    order_id = fields.Many2one('account.move', ondelete='cascade')
    description = fields.Text(string="Error Details")


class AccountEdiFormat(models.Model):
    _inherit = 'account.edi.format'

    def _get_move_applicability(self, move):
        if self.code != 'eg_eta':
            return super()._get_move_applicability(move)
        # <-- this decides IF the eg_eta format applies to this move at all

    def _check_move_configuration(self, move):
        if self.code != 'eg_eta':
            return super()._check_move_configuration(move)
        # <-- this decides WHAT fields it demands (address, barcode, etc.)