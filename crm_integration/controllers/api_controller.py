from odoo import http
from odoo.http import request
import json


class CrmIntegrationAPI(http.Controller):

    @http.route('/api/v1/create_customer', type='http', auth='public', methods=['POST'], csrf=False)
    def create_customer(self, **kwargs):
        try:
            payload = json.loads(request.httprequest.data)

            name = payload.get('name')
            phone = payload.get('phone')
            email = payload.get('email')
            address = payload.get('address')
            state_name = payload.get('state')

            # 1. Extract the new customer code from the payload
            customer_code = payload.get('crm_customer_code')

            if not name:
                return request.make_json_response({'status': 'error', 'message': 'Customer name is required.'},
                                                  status=400)

            egypt = request.env['res.country'].sudo().search([('code', '=', 'EG')], limit=1)

            state_id = False
            if state_name and egypt:
                state_record = request.env['res.country.state'].sudo().search([
                    ('country_id', '=', egypt.id),
                    ('name', '=ilike', state_name)
                ], limit=1)

                if state_record:
                    state_id = state_record.id

            # 2. Add the customer_code to the creation dictionary
            new_customer = request.env['res.partner'].sudo().create({
                'name': name,
                'phone': phone,
                'email': email,
                'street': address,
                'is_company': False,
                'created_via_api': True,
                'country_id': egypt.id if egypt else False,
                'state_id': state_id,
                'crm_customer_code': customer_code  # Injecting the code here
            })

            return request.make_json_response({
                'status': 'success',
                'message': 'Customer created successfully',
                'customer_id': new_customer.id,
                'location_details': {
                    'country_assigned': egypt.name if egypt else 'Not Found',
                    'state_matched': state_record.name if state_id else 'No Match Found'
                }
            }, status=201)

        except Exception as e:
            return request.make_json_response({'status': 'error', 'message': str(e)}, status=500)

    @http.route('/api/v1/create_invoice', type='http', auth='public', methods=['POST'], csrf=False)
    def create_invoice(self, **kwargs):
        try:
            payload = json.loads(request.httprequest.data)

            cust_data = payload.get('customer', {})
            product_name = payload.get('product_name')
            quantity = float(payload.get('quantity', 1.0))
            price = float(payload.get('price', 0.0))

            if not cust_data.get('name') or not product_name:
                return request.make_json_response(
                    {'status': 'error', 'message': 'Customer name and product_name are required.'}, status=400)

            # --- 1. SMART FIND OR CREATE CUSTOMER ---
            partner = False
            crm_code = cust_data.get('crm_customer_code')
            email = cust_data.get('email')
            name = cust_data.get('name')

            # Check 1: Try to find by unique CRM code
            if crm_code:
                partner = request.env['res.partner'].sudo().search([('crm_customer_code', '=', crm_code)], limit=1)

            # Check 2: If not found by code, try finding by exact email match
            if not partner and email:
                partner = request.env['res.partner'].sudo().search([('email', '=', email)], limit=1)

            # Check 3: If still not found, check for an exact name match (case-insensitive)
            if not partner and name:
                partner = request.env['res.partner'].sudo().search([('name', '=ilike', name)], limit=1)

            # Check 4: If all searches fail, create a brand new customer
            if not partner:
                egypt = request.env['res.country'].sudo().search([('code', '=', 'EG')], limit=1)
                state_id = False
                if cust_data.get('state') and egypt:
                    state_record = request.env['res.country.state'].sudo().search([
                        ('country_id', '=', egypt.id),
                        ('name', '=ilike', cust_data.get('state'))
                    ], limit=1)
                    if state_record:
                        state_id = state_record.id

                partner = request.env['res.partner'].sudo().create({
                    'name': name,
                    'phone': cust_data.get('phone'),
                    'email': email,
                    'street': cust_data.get('address'),
                    'country_id': egypt.id if egypt else False,
                    'state_id': state_id,
                    'crm_customer_code': crm_code,
                    'created_via_api': True
                })

            # --- 2. FIND OR CREATE PRODUCT ---
            product = request.env['product.product'].sudo().search([('name', '=ilike', product_name)], limit=1)
            if not product:
                product = request.env['product.product'].sudo().create({
                    'name': product_name,
                    'list_price': price,
                    'type': 'consu'
                })

            invoice = request.env['account.move'].sudo().create({
                'move_type': 'out_invoice',
                'partner_id': partner.id,
                'invoice_line_ids': [(0, 0, {
                    'product_id': product.id,
                    'name': product.name,
                    'quantity': quantity,
                    'price_unit': price,
                })]
            })

            # COMMAND ODOO TO POST (CONFIRM) THE INVOICE
            invoice.action_post()

            return request.make_json_response({
                'status': 'success',
                'message': 'Invoice created and posted successfully',
                'invoice_id': invoice.id,
                'invoice_name': invoice.name,  # This will now return the official sequence number!
                'customer_assigned': partner.name,
                'was_customer_created_new': partner.created_via_api if not crm_code else False
            }, status=201)

        except Exception as e:
            return request.make_json_response({'status': 'error', 'message': str(e)}, status=500)