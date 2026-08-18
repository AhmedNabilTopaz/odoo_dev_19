from odoo import models, fields, api
import math
import logging
import json
import requests
import hashlib
import qrcode
import urllib3
import ssl
from io import BytesIO
from odoo.exceptions import ValidationError

class CustomHttpAdapter (requests.adapters.HTTPAdapter):
    # "Transport adapter" that allows us to use custom ssl_context.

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


LOGGER = logging.getLogger(__name__)


def format_number(num):
    # return abs(round(num, 9))
    return math.floor(abs(num) * 100000)/100000


class AccountMove(models.Model):
    _inherit = 'account.move'

    ereceipt_uuid = fields.Char(readonly=True)
    previous_ereceipt_uuid = fields.Char(compute='compute_previous_ereceipt_uuid')
    ereceipt_status = fields.Char(readonly=True)
    submission_uuid = fields.Char(readonly=True)
    long_uuid = fields.Char(readonly=True)
    erceipt_url = fields.Char(readonly=True)
    erceipt_log_ids = fields.One2many(comodel_name="account.move.erceipt.log", inverse_name="order_id", string="", required=False, )
    # qr_code = fields.Binary(compute='generate_qr_code')

    invoice_location_id = fields.Many2one(
        'stock.location',
        string="Source Location",
        compute='_compute_invoice_location',
        store=True,
        readonly=False,
        help="The source location for this invoice"
    )

    #A sign/Flag that shows either using deafault location or no Uses in the constraints
    use_default_location = fields.Boolean(
        string="Uses Default Location",
        compute='_compute_invoice_location',
        store=True
    )

    location_code = fields.Many2one(
        'custom.location.line',
        string="Location Data",
        compute='_compute_location_code',
        store=True
    )

    # depends on the partner_id (Customer) or invoice lines change
    @api.depends('partner_id', 'invoice_line_ids')
    def _compute_invoice_location(self):
        # Resets fields before re-computing to avoid disconflex data
        for invoice in self:
            invoice.invoice_location_id = False
            invoice.use_default_location = False

            # skip Non-Customer Invoices which has no SO , DN
            if invoice.move_type not in ('out_invoice', 'out_refund'):
                continue

            # Later in the code
            pickings = invoice._get_related_pickings()

            # Case 1 : Customer Type : "Company"
            if invoice.partner_id.is_company:
                invoice.invoice_location_id = pickings[0].location_id if pickings else None
                continue

            # Case 2 : Customer Type : "Individual"
            # has_so : checks linked S.O
            has_so = bool(invoice.invoice_line_ids.mapped('sale_line_ids'))
            # has_dn : checks if there is a valid picking
            has_dn = bool(pickings)

            # The Main Logic
            if has_so and has_dn:
                invoice.invoice_location_id = pickings[0].location_id
            else:
                default_line = self.env['custom.location.line'].search([
                    ('company_id', '=', invoice.company_id.id),
                    ('is_default', '=', True)
                ], limit=1)
                if default_line:
                    invoice.invoice_location_id = default_line.location_id
                    invoice.use_default_location = True

    #finds picking lines to the invoice's S.O
    def _get_related_pickings(self):
        sale_orders = self.invoice_line_ids.mapped('sale_line_ids.order_id')
        return sale_orders.mapped('picking_ids').filtered(
            lambda p: p.state in ['assigned', 'done', 'confirmed']
        )                    

    #Block manual Changes to location if _use_default_location=True
    @api.constrains('invoice_location_id')
    def _check_default_location(self):
        for invoice in self:
            if invoice.use_default_location:
                default_line = self.env['custom.location.line'].search([
                    ('company_id', '=', invoice.company_id.id),
                    ('is_default', '=', True)
                ], limit=1)
                if invoice.invoice_location_id != default_line.location_id:
                    raise ValidationError("Location cannot be changed when using default location!")

    # It uses The Custom Code that was in the settings config lines i Could u related but it didn't work
    @api.depends('invoice_location_id')
    def _compute_location_code(self):
        for invoice in self:
            if invoice.invoice_location_id:
                custom_loc = self.env['custom.location.line'].search([
                    ('location_id', '=', invoice.invoice_location_id.id),
                    ('company_id', '=', invoice.company_id.id)
                ], limit=1)
                invoice.location_code = custom_loc

    @api.model
    def compute_previous_ereceipt_uuid(self):
        for rec in self:
            previous_order = self.env['pos.order'].search([
                ('create_date', '<=', rec.create_date),
                ('config_id', '=', rec.config_id.id),
            ], order='create_date desc', limit=1)
            if previous_order:
                rec.previous_ereceipt_uuid = previous_order.ereceipt_uuid or ''
            else:
                rec.previous_ereceipt_uuid = ''

    # @api.model
    # def create_from_ui(self, orders):
    #     order_ids = super(PosOrder, self).create_from_ui(orders)
    #     pos_orders = self.browse(order_ids)
    #     for o in pos_orders:
    #         try:
    #             o.send_single_receipt()
    #         except Exception as e:
    #             LOGGER.info('Error During Submitting Ereceipt ---> %s, %s' %(e, o.name))
    #             continue
    #
    #     return order_ids

    def get_tax_total(self):
        tax_total = {}
        for line in self.invoice_line_ids:
            taxable_items = line.get_taxable_items()
            for key,val in taxable_items.items():
                if not key in tax_total:
                    tax_total[key] = taxable_items[key].copy()
                else:
                    tax_total[key]['amount'] += taxable_items[key]['amount']

        for key, tax_item in tax_total.items():
            tax_item["amount"] = format_number(tax_item["amount"])

        return tax_total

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

    def generat_uuid(self, eta_inv):
        serialized_invoice = self._serialize_for_signing(eta_inv)
        # LOGGER.info('serialized_invoice :---> %s' % serialized_invoice)
        uuid = hashlib.sha256(serialized_invoice.encode()).hexdigest()
        # LOGGER.info('uuid :---> %s' %uuid)
        return uuid

    # @api.depends('invoice_line_ids','invoice_line_ids.sales_total','invoice_line_ids.price_total','invoice_line_ids.discount')
    # def _compute_total_amount(self):
    #     for rec in self:
    #         currency = rec.currency_id
    #         comp_currency = rec.company_currency_id
    #         inv_date = rec.date
    #         company = rec.company_id or self.env.user.company_id
    #         # price_unit = currency._convert(rec.price_unit, comp_currency, company, inv_date)
    #         # rec.total_sales_amount = sum( line.sales_total for line in rec.invoice_line_ids )
    #         rec.total_sales_amount = sum( rec.invoice_line_ids.mapped('sales_total') )
    #         rec.total_discount_amount = sum( line.sales_total * (line.discount / 100.0) for line in rec.invoice_line_ids )
    #         rec.net_amount = sum( line.net_total for line in rec.invoice_line_ids )
    #         # rec.extra_discount_amount = currency._convert(rec.ks_amount_discount, comp_currency, company, inv_date)
    #         # rec.total_items_discount_amount = currency._convert(0 , comp_currency, company, inv_date)
    #         rec.extra_discount_amount =0
    #         rec.total_items_discount_amount = currency._convert(0 , comp_currency, company, inv_date) if inv_date else 0
    #         rec.total_amount = rec.net_amount + (currency._convert(rec.amount_tax , comp_currency, company, inv_date) if inv_date else rec.amount_tax ) - rec.extra_discount_amount - rec.total_items_discount_amount

    def get_pervious_uuid(self):
        return self.previous_ereceipt_uuid

    def get_header(self):
        currency = self.company_id.currency_id
        header = {
            "dateTimeIssued": self.create_date.strftime('%Y-%m-%dT%H:%M:%SZ'),
            "receiptNumber": self.name,
            "uuid": "",
            "previousUUID": "",
            "currency": currency.name,
            # "id": self.company_id.vat,
            # "name": self.company_id.name
        }
        # if currency.name != 'EGP':
        #     header["exchangeRate"] = 1 / currency.rate
        #
        # refunded_order = self.lines.mapped('refunded_orderline_id.order_id')
        # if refunded_order:
        #     header["referenceUUID"] = refunded_order[0].ereceipt_uuid

        return header

    def get_document_type(self):
        refunded_order = False
        if self.move_type == 'out_refund':
            refunded_order = True

        if not refunded_order:
            return {
                "receiptType": 'S',
                "typeVersion": '1.2',
            }
        elif refunded_order:
            return {
                "receiptType": 'R',
                "typeVersion": '1.2',
            }

    def get_seller(self):
        seller = {
            "rin": self.company_id.vat,
            "companyTradeName": self.company_id.name,
            "branchCode": self.location_code.branch_code or '0',
            "branchAddress": {
                "country": self.company_id.country_id.code or "",
                "governate": self.company_id.city or "",
                "regionCity": self.company_id.region_city or "",
                "street": self.company_id.street or "",
                "buildingNumber": self.company_id.building_number or "",
                "postalCode": self.company_id.zip or "",
                "floor": self.company_id.floor or "",
                "room": self.company_id.room or "",
                "landmark": self.company_id.landmark or "",
                "additionalInformation": self.company_id.additional_information or ""
            },
            "deviceSerialNumber": self.location_code.location_code,
            "activityCode": self.company_id.activity_code,
        }
        return seller

    def get_buyer(self):
        buyer_type = "P"
        buyer = {
            "type": buyer_type,
            "id": "",
            "name": "",
            "mobileNumber": "",
        }
        if buyer_type != "P":
            buyer.update({
                "id": self.partner_id.vat,
                "name": self.partner_id.name,
                "mobileNumber": self.partner_id.mobile,
                "paymentNumber": self.name,
            })
        return buyer

    def get_item_data(self):
        data = []
        for line in self.invoice.line.ids.filtered(lambda l: l.product_id.type == 'product' and l.price_unit and l.qty):
            line_taxes = line.get_formated_line_taxes()
            # tax_amount = self.amount_tax if line.tax_ids else 0
            # discount_amount = sum(d['amount'] for d in line.get_line_discount())
            price_unit_untaxed = line.price_unit / 1.14 if line.tax_ids else line.price_unit
            data.append({
                "internalCode": line.product_id.default_code or line.product_id.barcode,
                "description": line.product_id.name,
                "itemType": line.product_id.item_type,
                "itemCode": line.product_id.item_code,
                "unitType": line.product_id.uom_id.unit_type,
                "quantity": format_number(line.quantity),
                "unitPrice": format_number(price_unit_untaxed),
                "netSale": format_number(line.quantity * price_unit_untaxed - line.discount_amount_currency),
                "totalSale": format_number(line.quantity * price_unit_untaxed),
                "total": format_number(line.price_total),
                "commercialDiscountData": line.discount_amount_currency,
                "itemDiscountData": [],
                "taxableItems": line_taxes,
            })
        return data

    def get_payment_method(self):
        if self.payment_id:
            if self.payment_id[0].payment_method_id.journal_id.type == 'cash':
                return 'C'
            else:
                return 'V'
        else:
            return 'C'

    # def get_tax_totals(self, lines):
    #     tax_totals = {}
    #     for inv_lines in lines:
    #         for tax_line in inv_lines["taxableItems"]:
    #             tax_type = tax_line["taxType"]
    #             tax_values = {
    #                 "taxType": tax_type,
    #                 "amount": 0
    #             }
    #             tax_totals.setdefault(tax_type, tax_values.copy())
    #             tax_totals[tax_type]["amount"] += tax_line["amount"]
    #
    #     for tax_data in tax_totals.values():
    #         tax_data["amount"] = format_number(tax_data["amount"])
    #
    #     return list(tax_totals.values())

    def get_extra_receipt_discount(self):
        discount_data = []
        for line in self.lines.filtered(lambda l: l.product_id.type != 'product'):
            discount_data.append({
                "amount": format_number(line.price_subtotal),
                "description": line.product_id.name,
            })
        return discount_data

    def get_single_document_data(self):
        item_data = self.get_item_data()
        # tax_totals = self.get_tax_totals(item_data)
        totalSales = sum(d["totalSale"] for d in item_data)
        netAmount = sum(d["netSale"] for d in item_data)
        totalCommercialDiscount = sum(d["amount"] for l in item_data for d in l["commercialDiscountData"])
        totalItemsDiscount = sum(d["amount"] for l in item_data for d in l["itemDiscountData"])

        data = {
            "header": self.get_header(),
            "documentType": self.get_document_type(),
            "seller": self.get_seller(),
            "buyer": self.get_buyer(),
            "itemData": item_data,
            "totalSales": format_number(totalSales),
            "totalCommercialDiscount": format_number(totalCommercialDiscount),
            "totalItemsDiscount": format_number(totalItemsDiscount),
            "extraReceiptDiscountData": self.get_extra_receipt_discount(),
            "netAmount": format_number(netAmount),
            "feesAmount": 0.0,
            "totalAmount": format_number(self.amount_total),
            # "totalDiscountAmount": self.total_discount_amount,
            # "totalSalesAmount": self.total_sales_amount,
            "taxTotals":self.amount_tax,
            "paymentMethod": self.get_payment_method(),
            # "totalItemsDiscountAmount": 0,
            # "adjustment": 0.0,
            # "adjustment": 0.0,
            # "adjustment": 0.0,
        }
        uuid = self.generat_uuid(data)
        data["header"]["uuid"] = uuid
        self.ereceipt_uuid = uuid
        self.erceipt_url = self.get_receipt_submission_url()
        self.env.cr.commit()
        return data

    def send_single_receipt(self):
        if not self.location_code.location_code:
            return
        body = {
            "receipts": []
        }
        body["receipts"].append(self.get_single_document_data())
        # access_token = self.config_id.get_access_token()
        access_token = self.company_id.get_access_token()
        api_url = self.company_id.get_api_url()
        api_full_url = api_url + '/api/v1.0/receiptsubmissions'
        LOGGER.info(body)
        data_signed = json.dumps(body, ensure_ascii=False).encode('utf-8')
        LOGGER.info(data_signed)
        with (
            get_legacy_session() as s,
            s.post(api_full_url, data=data_signed,
                                headers={"Content-type": "application/json", "cache-control": "no-cache",
                                         'Authorization': 'Bearer ' + access_token }) as response
        ):
        # response = requests.post(api_full_url, data=data_signed,
        #                         headers={"Content-type": "application/json", "cache-control": "no-cache",
        #                                  'Authorization': 'Bearer ' + access_token })
            if response.status_code in [200, 201, 202]:
                response_data = response.json()
                LOGGER.info(response_data)
                self.submission_uuid = response_data.get("submissionId", False)
                for d in response_data.get('acceptedDocuments', []):
                    if d['uuid'] == self.ereceipt_uuid:
                        self.ereceipt_status = 'successful'
                        self.long_uuid = d['longId']
                for r in response_data.get('rejectedDocuments', []):
                    if r["uuid"] == self.ereceipt_uuid:
                        self.ereceipt_status = 'failed'
                        LOGGER.info('Error --> %s' % r["error"])
                        self.env['account.move.erceipt.log'].create({
                            'description': r["error"],
                            'order_id': self.id,
                        })
            else:
                self.ereceipt_status = 'failed'
                LOGGER.info('STATUS CODE --> %s' %response.status_code)
                LOGGER.info('body --> %s' %vars(response))
                self.env['account.move.erceipt.log'].create({
                    'description': response.status_code,
                    'order_id': self.id,
                })

    def send_eta_erecipt(self):
        for inv in self:
            if inv.move_type == "out_invoice" or "out_refund":
                try:
                    inv.send_single_receipt()
                except Exception as e:
                    LOGGER.info('Error During Submitting Ereceipt ---> %s, %s' %(e, inv.name))
                continue

        return True

    def _export_for_ui(self, order):
        res = super()._export_for_ui(order)
        res['ereceipt_qr_code'] = order.generate_qr_code()
        return res

    # def get_document_data(self):
    #     docs_data = []
    #     for inv in self:
    #         data = inv.get_single_document_data()
    #
    #         if inv.document_type_version == '1.0':
    #             # api_url = self.company_id.get_api_url()
    #             # api_url = 'https://localhost:44306/api/signer/sign'
    #             # api_url = 'https://localhost:5001/api/signer/sign'
    #             api_url = self.company_id.token_url
    #             body = {
    #                 "jsonToBeSigned": str(data),
    #                 # "tokenPin": "65174140",
    #                 "tokenPin": self.company_id.pin_code,
    #                 "tokenCertificate":"Egypt Trust Sealing CA"
    #             }
    #             body = json.dumps(body)
    #             response = requests.post(api_url, data=body,
    #                                      headers={"Content-type": "application/json", "cache-control": "no-cache"},verify=False)
    #             res = response.json()
    #             print(res)
    #             data = res["documents"][0]
    #         docs_data.append(data)
    #     # return data
    #     return docs_data
    #
    # def action_post_tax(self):
    #     invoice_by_name = {}
    #     for inv in self:
    #         invoice_by_name[inv.name or inv.number] = inv
    #     access_token = self.company_id.get_access_token()
    #     data = self.get_document_data()
    #     data = {'documents': data}
    #     api_url = self.company_id.get_api_url()
    #     api_full_url = api_url + '/api/v1.0/documentsubmissions'
    #     data_signed = json.dumps(data, ensure_ascii = False).encode('utf-8')
    #     # data_signed = json.dumps(data)
    #     response = requests.post(api_full_url, data=data_signed,
    #                             headers={"Content-type": "application/json", "cache-control": "no-cache",
    #                                      'Authorization': 'Bearer ' + access_token })
    #     if response.status_code in [200, 201, 202]:
    #         res = response.json()
    #         print(res)
    #         url = self.company_id.get_api_url()
    #         eta_submission_id = res['submissionId']
    #         for acc_doc in res['acceptedDocuments']:
    #             inv_name = acc_doc['internalId']
    #             invoice = invoice_by_name[inv_name]
    #             eta_long_id = acc_doc.get('longId', '')
    #             eta_uuid = acc_doc.get('uuid', '')
    #             eta_url = url + '/documents/' + eta_uuid
    #             invoice.write({
    #                 'eta_uuid': eta_uuid,
    #                 'eta_url': eta_url,
    #                 'eta_public_url': eta_url + '/share/' + eta_long_id,
    #                 'eta_submission_id': eta_submission_id,
    #                 # 'eta_pdf_url': "https://api-portal.preprod.invoicing.eta.gov.eg/api/v1/documents/" + eta_uuid + "/pdf",
    #                 'eta_pdf_url': url + '/print/documents/' + eta_uuid,
    #                 'eta_long_id': eta_long_id,
    #                 'eta_hash_key': acc_doc.get('hashKey', ''),
    #                 # 'is_eta_submit_successful': True,
    #                 'einvoice_state': 'In progress',
    #             })
    #     else:
    #         LOGGER.info(response.status_code)
    #         LOGGER.info(vars(response))

    def get_receipt_submission_url(self):
        uuid = self.ereceipt_uuid
        create_date = self.create_date.strftime('%Y-%m-%dT%H:%M:%SZ')
        url = "http://invoicing.eta.gov.eg/receipts/search/%s/share/%s" %(uuid, create_date)
        return url

    def get_qr_code_data(self):
        url = self.get_receipt_submission_url()
        total = format_number(self.amount_total)
        vat = self.company_id.vat
        data = "%s#Total:%s,IssuerRIN:%s" % (url, total, vat)
        return data

    def generate_qr_code(self):
        for rec in self:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(rec.get_qr_code_data())
            qr.make(fit=True)
            img = qr.make_image()
            temp = BytesIO()
            img.save(temp, format="PNG")
            # qr_image = base64.b64encode(temp.getvalue())
            # qr_code = qr_image
            return temp.getvalue()

    def action_get_json(self):
        body = {
            "receipts": []
        }
        body["receipts"].append(self.get_single_document_data())

        context = dict(self._context)
        context.update({'default_contract_json': json.dumps(body, ensure_ascii=False).encode('utf-8')})
        return {

            'name': 'Receipt Json',
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'pos.order.receipt.json.wizard',
            'type': 'ir.actions.act_window',
            'target': 'new',
            'context': context,
        }
    
# class PosOrderLine(models.Model):
#     _inherit = 'pos.order.line'
#
#     def get_line_discount(self):
#         line_discount = []
#         if self.discount:
#             if self.tax_ids:
#                 price_unit_untaxed = self.price_unit / 1.14
#             else:
#                 price_unit_untaxed = self.price_unit
#             line_discount = [{
#                 "amount": format_number(self.qty * price_unit_untaxed * self.discount/100),
#                 "description": "Item Discount"
#             }]
#         return line_discount
#
#     def get_commercial_discount(self):
#         commercial_discount = []
#         # if self.product_id. :
#         #     line_discount = [{
#         #         "amount": (self.qty * self.price_unit) - self.price_subtotal,
#         #         "description": "Item Discount"
#         #     }]
#         return commercial_discount
#
#     def get_line_taxes(self):
#         items = {}
#         comp_currency = self.company_id.currency_id
#         create_date = self.order_id.create_date
#         company = self.company_id or self.env.user.company_id
#         price_unit_wo_discount = self.price_unit * (1 - (self.discount / 100.0))
#
#         taxes_res = self.tax_ids.compute_all(price_unit_wo_discount,
#                                                quantity=self.qty,
#                                                currency=comp_currency,
#                                                product=self.product_id,
#                                                partner=self.order_id.partner_id)
#
#         # for tax_item in taxes_res['taxes']:
#         #     tax_id = tax_item['id']
#         #     tax = self.env['account.tax'].browse(tax_id)
#         #     tax_item_amount = tax_item['amount']
#         for tax in self.tax_ids:
#             taxable_amount = self.qty * (1 - (self.discount / 100.0)) * self.price_unit / 1.14
#             tax_item_amount = 0.14 * taxable_amount
#             if not tax.tax_type in items:
#                 items[tax.tax_type] = {
#                     "taxType": tax.tax_type,
#                     "subType": tax.sub_type,
#                     "rate": tax.amount,
#                     "amount": tax_item_amount,
#                 }
#             else:
#                 items[tax.tax_type] += tax_item_amount
#         return list(items.values())
#
#     def get_formated_line_taxes(self):
#         line_taxes = self.get_line_taxes()
#         for line_tax in line_taxes:
#             line_tax["rate"] = format_number(line_tax["rate"])
#             line_tax["amount"] = format_number(line_tax["amount"])
#         return line_taxes
#
#
#

class InvoiceReceiptLog(models.Model):
    _name = 'account.move.erceipt.log'
    _description = 'Invoice Receipt Log'
    _order = 'id desc'

    order_id = fields.Many2one(comodel_name="account.move", ondelete='cascade' )
    description = fields.Text()
