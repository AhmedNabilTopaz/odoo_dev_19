# -*- coding: utf-8 -*-
import json
import logging

from odoo import http, fields
from odoo.exceptions import AccessDenied
from odoo.http import request


_logger = logging.getLogger(__name__)


# ----------------------------------------------------------
# Centralized API Error Helper
# ----------------------------------------------------------
def api_error(code, message):
    return {"success": False, "error": {"code": code, "message": message}}


def get_request_data(kwargs):
    """Return normalized payload data for JSON-RPC routes."""
    if kwargs:
        return kwargs
    if isinstance(request.params, dict):
        return request.params
    return {}


# ----------------------------------------------------------
# Auth Helper — validates token and returns token record
# ----------------------------------------------------------
def authenticate_token(endpoint):
    """
    Reads Authorization header, validates the token,
    checks is_active flag, and switches request env to token user.

    Returns (token_record, error_response)
    - If valid: (token_record, None)
    - If invalid: (None, api_error(...))
    """
    auth_header = request.httprequest.headers.get('Authorization', '')

    if not auth_header:
        return None, api_error("AUT001", "Missing Authorization header")

    # Support both "Bearer <token>" and raw token
    token_value = auth_header.replace('Bearer ', '').strip()

    if not token_value:
        return None, api_error("AUT001", "Missing Authorization header")

    token_record = request.env['api.access.token'].sudo().search([('token', '=', token_value)], limit=1)

    if not token_record:
        return None, api_error("AUT002", "Invalid or unknown token")

    if not token_record.is_active:
        return None, api_error("AUT003", "Token is revoked or inactive")

    # Check endpoint permission
    if token_record.allowed_endpoints != 'all':
        if token_record.allowed_endpoints != endpoint:
            return None, api_error("AUT004", f"This token is not allowed to access the '{endpoint}' endpoint")

    # Switch env to the token's user
    request.update_env(user=token_record.user_id)

    # Update last_used timestamp
    token_record.sudo().write({'last_used': fields.Datetime.now()})

    return token_record, None


# ----------------------------------------------------------
# Log Helper — writes audit log record
# ----------------------------------------------------------
def write_log(token_record, endpoint, params=None, records_returned=0, status='success', error_code=None,
              error_message=None):
    """Write an audit log entry for every API call."""
    try:
        request.env['api.access.log'].sudo().create({'token_id': token_record.id if token_record else False,
            'user_id': token_record.user_id.id if token_record else False, 'endpoint': endpoint,
            'ip_address': request.httprequest.remote_addr, 'request_params': json.dumps(params) if params else False,
            'records_returned': records_returned, 'status': status, 'error_code': error_code,
            'error_message': error_message, })
    except Exception:
        # Never let logging crash the actual API response
        pass


# ----------------------------------------------------------
# RSMS Invoice Controller
# ----------------------------------------------------------
class RSMSInvoiceController(http.Controller):

    @http.route('/api/rsms/login', type='json2', auth='none', methods=['POST'], csrf=False)
    def rsms_login(self, **kwargs):
        """
        Single-step R.S.M.S login.
        Accepts login + password, authenticates against Odoo,
        and returns a Bearer token in one call.
        No separate /api/rsms/token call needed.
        """
        try:
            data = get_request_data(kwargs)
            login = data.get('login')
            password = data.get('password')

            if not all([login, password]):
                return api_error("REQ002", "Missing required fields (login, password)")

            credential = {
                'login': login,
                'password': password,
                'type': 'password',
            }
            user_agent_env = {
                'interactive': True,
                'base_location': request.httprequest.url_root.rstrip('/'),
                'HTTP_HOST': request.httprequest.environ.get('HTTP_HOST'),
                'REMOTE_ADDR': request.httprequest.environ.get('REMOTE_ADDR'),
            }
            auth_info = request.env['res.users'].sudo()._login(
                credential,
                user_agent_env=user_agent_env,
            )
            uid = auth_info.get('uid')

            if not uid:
                return api_error("AUT005", "Invalid login credentials")

            user = request.env['res.users'].sudo().browse(uid).exists()
            if not user:
                return api_error("AUT005", "Invalid login credentials")

            if auth_info.get('mfa') != 'skip' and user._mfa_url():
                return api_error("AUT006", "Multi-factor authentication is not supported by this API")

            # ----------------------------------------------------------
            # FIND OR CREATE TOKEN FOR THIS USER
            # ----------------------------------------------------------
            token_model = request.env['api.access.token'].sudo()

            token_record = token_model.search([
                ('user_id', '=', user.id),
                ('is_active', '=', True),
                ('allowed_endpoints', 'in', ['all', 'rsms']),
            ], order='create_date desc', limit=1)

            if not token_record:
                token_record = token_model.create({
                    'name': f'RSMS Token - {user.name}',
                    'user_id': user.id,
                    'allowed_endpoints': 'rsms',
                    'note': f'Auto-generated on login for user {user.name}.',
                })

            # ----------------------------------------------------------
            # RETURN TOKEN
            # ----------------------------------------------------------
            return {
                "success": True,
                "uid": uid,
                "name": user.name,
                "token": token_record.token,
                "token_type": "Bearer",
            }

        except AccessDenied:
            return api_error("AUT005", "Invalid login credentials")
        except Exception as e:
            request.env.cr.rollback()
            _logger.exception("RSMS login failed")
            return api_error("SRV001", f"Internal server error: {str(e)}")

    @http.route('/api/rsms/invoices', type='json2', auth='public', methods=['POST'], csrf=False)
    def get_posted_invoices(self, **kwargs):
        """
        Encopedia RSMS API
        Returns ONLY POSTED customer invoices
        Filtered by date range and analytic-account-based location
        """

        ENDPOINT = 'rsms'

        try:
            # ----------------------------------------------------------
            # AUTHENTICATION (TOKEN)
            # ----------------------------------------------------------
            token_record, auth_error = authenticate_token(ENDPOINT)

            if auth_error:
                write_log(None, endpoint='/api/rsms/invoices', status='failed', error_code=auth_error['error']['code'],
                    error_message=auth_error['error']['message'])
                return auth_error

            data = get_request_data(kwargs)

            if not data:
                err = api_error("REQ001", "Empty request body")
                write_log(token_record, '/api/rsms/invoices', status='failed', error_code='REQ001',
                          error_message='Empty request body')
                return err

            date_from = data.get('date_from')
            date_to = data.get('date_to')

            if not all([date_from, date_to]):
                err = api_error("REQ002", "Missing required fields (date_from, date_to)")
                write_log(token_record, '/api/rsms/invoices', params=data, status='failed', error_code='REQ002',
                          error_message='Missing required fields')
                return err

            # ----------------------------------------------------------
            # GET ANALYTIC ACCOUNTS BASED ON USER'S BRANCHES
            # ----------------------------------------------------------
            user = token_record.user_id

            # Get all analytic prefixes for this user
            branches = user.rsms_branch_mapping_ids.filtered(lambda b: b.active)

            if not branches:
                err = api_error("ANA001", "No RSMS Branches configured for this user")
                write_log(token_record, '/api/rsms/invoices', params=data, status='failed', error_code='ANA001',
                          error_message='No branches assigned to user')
                return err

            # Collect all prefixes (e.g. ['9', '8', '7'])
            prefixes = [b.analytic_prefix for b in branches if b.analytic_prefix]

            if not prefixes:
                err = api_error("ANA002", "No analytic prefixes found in user branches")
                write_log(token_record, '/api/rsms/invoices', params=data, status='failed', error_code='ANA002',
                          error_message='No prefixes defined')
                return err

            # Search analytic accounts that start with any of the user's prefixes
            # analytic_locations = request.env['account.analytic.account'].sudo().search([]).filtered(
            #     lambda account: any((account.name or '').startswith(prefix) for prefix in prefixes)
            # )

            domain = ['|'] * (len(prefixes) - 1) if len(prefixes) > 1 else []
            for prefix in prefixes:
                domain += [('name', '=like', f'{prefix}%')]

            analytic_locations = request.env['account.analytic.account'].sudo().search(domain)

            if not analytic_locations:
                err = api_error("ANA003", f"No analytic accounts found for prefixes: {prefixes}")
                write_log(token_record, '/api/rsms/invoices', params=data, status='failed', error_code='ANA003',
                          error_message='No matching analytic accounts')
                return err

            location_analytic_ids = set(analytic_locations.ids)

            # ----------------------------------------------------------
            # USE SQL TO FIND MATCHING INVOICE IDS (fast DB-level filter)
            # ----------------------------------------------------------
            # Instead of loading ALL invoices then filtering in Python,
            # use PostgreSQL jsonb_object_keys on analytic_distribution
            # to find only invoices whose lines reference our analytic accounts.
            request.env.cr.execute("""
                SELECT DISTINCT aml.move_id
                FROM account_move_line aml
                JOIN account_move am ON am.id = aml.move_id
                CROSS JOIN LATERAL jsonb_object_keys(
                    COALESCE(aml.analytic_distribution, '{}'::jsonb)
                ) AS ak(analytic_key)
                WHERE am.move_type   = 'out_invoice'
                  AND am.state       = 'posted'
                  AND am.invoice_date >= %s
                  AND am.invoice_date <= %s
                  AND ak.analytic_key ~ '^\\d+$'
                  AND ak.analytic_key::int = ANY(%s)
            """, (date_from, date_to, list(location_analytic_ids)))

            matched_move_ids = [row[0] for row in request.env.cr.fetchall()]

            if not matched_move_ids:
                err = api_error("DAT001", "No posted invoices found for the given criteria")
                write_log(token_record, '/api/rsms/invoices', params=data, status='failed', error_code='DAT001',
                          error_message='No posted invoices found')
                return err

            # Load only the matched invoices (with prefetch for lines)
            invoices = request.env['account.move'].sudo().browse(matched_move_ids)
            # Prefetch invoice lines in a single query to avoid N+1
            invoices.mapped('invoice_line_ids')

            # ----------------------------------------------------------
            # BUILD RESPONSE
            # ----------------------------------------------------------
            invoice_data = []

            for inv in invoices.sorted(key=lambda i: i.invoice_date):
                total_discount = 0.0

                for line in inv.invoice_line_ids:
                    distribution = line.analytic_distribution or {}

                    analytic_ids_on_line = {int(key) for key in distribution.keys() if key.isdigit()}

                    if not analytic_ids_on_line & location_analytic_ids:
                        continue

                    if line.discount > 0:
                        discount_amount = (line.price_unit * line.quantity * line.discount) / 100
                        total_discount += discount_amount

                invoice_data.append({"invoice_number": inv.name, "invoice_type": "invoice",
                    "invoice_date": fields.Date.to_string(inv.invoice_date), "total_discount": round(total_discount, 2),
                    "subtotal": inv.amount_untaxed, "tax_total": inv.amount_tax, "total": inv.amount_total, })

            # ----------------------------------------------------------
            # LOG SUCCESS & RETURN
            # ----------------------------------------------------------
            write_log(token_record, endpoint='/api/rsms/invoices', params={'date_from': date_from, 'date_to': date_to},
                records_returned=len(invoice_data), status='success')

            return {"success": True, "application": "Encopedia RSMS", "count": len(invoice_data),
                "invoices": invoice_data}

        except Exception as e:
            request.env.cr.rollback()
            _logger.exception("RSMS invoices request failed")
            return api_error("SRV001", f"Internal server error: {str(e)}")
