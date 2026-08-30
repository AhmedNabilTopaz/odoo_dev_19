from odoo import http, fields, api
from odoo.http import request
from odoo.modules.registry import Registry
import json
import uuid
import traceback
from datetime import timedelta


class CrmIntegrationAPI(http.Controller):

    # ==========================================
    # HELPER: BULLETPROOF JSON RESPONSE
    # ==========================================
    def _json_response(self, data, status=200):
        return request.make_response(
            json.dumps(data),
            headers=[('Content-Type', 'application/json')],
            status=status
        )

    # ==========================================
    # HELPER: DATABASE AUTO-DETECT
    # ==========================================
    def _get_db_name(self, payload=None):
        if payload and payload.get('db'):
            return payload.get('db')
        if hasattr(request, 'db') and request.db:
            return request.db

        from odoo import tools
        config_db = tools.config.get('db_name')
        if isinstance(config_db, list) and config_db:
            return config_db[0]
        if isinstance(config_db, str) and config_db and config_db.lower() != 'false':
            return config_db.split(',')[0]
        return 'retail_tec'

    # ==========================================
    # HELPER: STATELESS TOKEN CHECKER
    # ==========================================
    def _check_bearer_token(self, env):
        auth_header = request.httprequest.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return False, self._json_response({'status': 'error', 'message': 'Missing Authorization header'}, 401)

        token = auth_header.split(' ')[1]
        user = env['res.users'].search([('api_token', '=', token)], limit=1)

        if not user:
            return False, self._json_response({'status': 'error', 'message': 'Unauthorized: Invalid Token'}, 401)

        if user.api_token_expiration and fields.Datetime.now() > user.api_token_expiration:
            user.write({'api_token': False, 'api_token_expiration': False})
            return False, self._json_response({'status': 'error', 'message': 'Unauthorized: Token has expired.'}, 401)

        return user, None

    # ==========================================
    # 1. LOGIN ENDPOINT
    # ==========================================
    @http.route('/api/v1/login', type='http', auth='public', methods=['POST'], csrf=False)
    def api_login(self, **kwargs):
        try:
            payload = json.loads(request.httprequest.data)
            username = payload.get('username', '').strip()
            password = payload.get('password', '').strip()

            # We removed the force_login backdoor - this API is now fully secure.
            if not username or not password:
                return self._json_response({'status': 'error', 'message': 'Missing username or password'}, 400)

            db = self._get_db_name(payload)

            try:
                registry = Registry(db)
            except Exception as e:
                return self._json_response({'status': 'error', 'message': f'Registry load failed for {db}'}, 500)

            with registry.cursor() as cr:
                env = api.Environment(cr, 1, {})
                user = env['res.users'].search([('login', '=', username)], limit=1)

                if not user:
                    return self._json_response({'status': 'error', 'message': f'User {username} not found in DB {db}'},
                                               401)

                # ==========================================
                # ENTERPRISE SECURITY: RAW SQL HASH VERIFICATION
                # ==========================================

                # 1. Bypass the ORM blindfold with raw SQL to get the true database hash
                cr.execute("SELECT password FROM res_users WHERE id = %s", [user.id])
                result = cr.fetchone()
                db_password_hash = result[0] if result else None

                if not db_password_hash:
                    return self._json_response({'status': 'error', 'message': 'User account has no password set'}, 401)

                # 2. Use Odoo's core passlib engine to mathematically compare the hashes
                password_correct = False
                try:
                    crypt_ctx = user._crypt_context()
                    # verify_and_update hashes "12345678" and compares it to the database string
                    valid, _ = crypt_ctx.verify_and_update(password, db_password_hash)
                    if valid:
                        password_correct = True
                except Exception as e:
                    import traceback
                    return self._json_response(
                        {'status': 'error', 'message': 'Encryption engine crashed', 'trace': traceback.format_exc()},
                        500)

                # 3. Block access immediately if the math does not match
                if not password_correct:
                    return self._json_response(
                        {'status': 'error', 'message': 'Invalid credentials - Incorrect password'}, 401)

                # ==========================================
                # SUCCESS: Generate and Save Token
                # ==========================================
                token = str(uuid.uuid4())
                expiration_time = fields.Datetime.now() + timedelta(days=30)

                user.write({
                    'api_token': token,
                    'api_token_expiration': expiration_time
                })

                return self._json_response({
                    'status': 'success',
                    'message': 'Authentication successful',
                    'database_used': db,
                    'token': token,
                    'expires_on': str(expiration_time)
                }, 200)

        except Exception as e:
            import traceback
            return self._json_response({'status': 'error', 'message': 'System Crash', 'trace': traceback.format_exc()},
                                       500)

    # ==========================================
    # 2. CREATE CUSTOMER ENDPOINT (SECURED)
    # ==========================================
    @http.route('/api/v1/create_customer', type='http', auth='public', methods=['POST'], csrf=False)
    def create_customer(self, **kwargs):
        try:
            payload = json.loads(request.httprequest.data)
            db = self._get_db_name(payload)
            registry = Registry(db)

            # Using stateless cursor to completely bypass the Odoo web framework
            with registry.cursor() as cr:
                env = api.Environment(cr, 1, {})

                user, error_response = self._check_bearer_token(env)
                if error_response:
                    return error_response

                name = payload.get('name')
                if not name:
                    return self._json_response({'status': 'error', 'message': 'Customer name is required.'}, 400)

                egypt = env['res.country'].search([('code', '=', 'EG')], limit=1)
                state_id = False
                state_name = payload.get('state')

                if state_name and egypt:
                    state_record = env['res.country.state'].search([
                        ('country_id', '=', egypt.id),
                        ('name', '=ilike', state_name)
                    ], limit=1)
                    if state_record:
                        state_id = state_record.id

                new_customer = env['res.partner'].create({
                    'name': name,
                    'phone': payload.get('phone'),
                    'email': payload.get('email'),
                    'street': payload.get('address'),
                    'is_company': False,
                    'created_via_api': True,
                    'country_id': egypt.id if egypt else False,
                    'state_id': state_id,
                    'crm_customer_code': payload.get('crm_customer_code')
                })

                return self._json_response({
                    'status': 'success',
                    'message': 'Customer created successfully',
                    'customer_id': new_customer.id,
                    'executed_by_user': user.name
                }, 201)

        except Exception as e:
            import traceback
            return self._json_response({'status': 'error', 'message': str(e), 'trace': traceback.format_exc()}, 500)

    # ==========================================
    # 3. CREATE INVOICE ENDPOINT (SECURED)
    # ==========================================
    @http.route('/api/v1/create_invoice', type='http', auth='public', methods=['POST'], csrf=False)
    def create_invoice(self, **kwargs):
        try:
            payload = json.loads(request.httprequest.data)
            db = self._get_db_name(payload)
            registry = Registry(db)

            # Using stateless cursor to completely bypass the Odoo web framework
            with registry.cursor() as cr:
                env = api.Environment(cr, 1, {})

                user, error_response = self._check_bearer_token(env)
                if error_response:
                    return error_response

                cust_data = payload.get('customer', {})
                product_name = payload.get('product_name')
                quantity = float(payload.get('quantity', 1.0))
                price = float(payload.get('price', 0.0))

                if not cust_data.get('name') or not product_name:
                    return self._json_response(
                        {'status': 'error', 'message': 'Customer name and product_name are required.'}, 400)

                partner = False
                crm_code = cust_data.get('crm_customer_code')
                email = cust_data.get('email')
                name = cust_data.get('name')

                if crm_code:
                    partner = env['res.partner'].search([('crm_customer_code', '=', crm_code)], limit=1)
                if not partner and email:
                    partner = env['res.partner'].search([('email', '=', email)], limit=1)
                if not partner and name:
                    partner = env['res.partner'].search([('name', '=ilike', name)], limit=1)

                if not partner:
                    egypt = env['res.country'].search([('code', '=', 'EG')], limit=1)
                    state_id = False
                    if cust_data.get('state') and egypt:
                        state_record = env['res.country.state'].search([
                            ('country_id', '=', egypt.id), ('name', '=ilike', cust_data.get('state'))
                        ], limit=1)
                        if state_record:
                            state_id = state_record.id

                    partner = env['res.partner'].create({
                        'name': name, 'phone': cust_data.get('phone'), 'email': email,
                        'street': cust_data.get('address'), 'country_id': egypt.id if egypt else False,
                        'state_id': state_id, 'crm_customer_code': crm_code, 'created_via_api': True
                    })

                product = env['product.product'].search([('name', '=ilike', product_name)], limit=1)
                if not product:
                    product = env['product.product'].create(
                        {'name': product_name, 'list_price': price, 'type': 'consu'})

                invoice = env['account.move'].create({
                    'move_type': 'out_invoice',
                    'partner_id': partner.id,
                    'invoice_line_ids': [
                        (0, 0,
                         {'product_id': product.id, 'name': product.name, 'quantity': quantity, 'price_unit': price})]
                })

                invoice.action_post()

                return self._json_response({
                    'status': 'success',
                    'message': 'Invoice created and posted successfully',
                    'invoice_id': invoice.id,
                    'invoice_name': invoice.name,
                    'customer_assigned': partner.name,
                    'executed_by_user': user.name
                }, 201)

        except Exception as e:
            import traceback
            return self._json_response({'status': 'error', 'message': str(e), 'trace': traceback.format_exc()}, 500)