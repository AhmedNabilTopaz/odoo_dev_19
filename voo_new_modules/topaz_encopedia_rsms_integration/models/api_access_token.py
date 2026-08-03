
import secrets
from odoo import models, fields, api


class ApiAccessToken(models.Model):
    _name = 'api.access.token'
    _description = 'API Access Token'
    _order = 'create_date desc'

    name = fields.Char(
        string='Label',
        required=True,
        help='A description for this token (e.g. RSMS Integration, Vending Machine #1)'
    )
    token = fields.Char(
        string='Token',
        readonly=True,
        copy=False,
        help='Auto-generated token. Keep this secret.'
    )
    user_id = fields.Many2one(
        'res.users',
        string='Linked User',
        required=True,
        help='The user this token acts as when calling the API'
    )
    is_active = fields.Boolean(
        string='Active',
        default=True,
        help='Uncheck to revoke API access without deleting the token'
    )
    allowed_endpoints = fields.Selection(
        selection=[
            ('all', 'All Endpoints'),
            ('rsms', 'RSMS Only'),
            ('vending', 'Vending Only'),
        ],
        string='Allowed Endpoints',
        default='all',
        required=True,
    )
    note = fields.Text(string='Notes')
    last_used = fields.Datetime(
        string='Last Used',
        readonly=True,
        help='Automatically updated on every API call'
    )
    log_ids = fields.One2many(
        'api.access.log',
        'token_id',
        string='Access Logs'
    )
    log_count = fields.Integer(
        string='Log Count',
        compute='_compute_log_count'
    )

    @api.depends('log_ids')
    def _compute_log_count(self):
        for rec in self:
            rec.log_count = len(rec.log_ids)

    @api.model_create_multi
    def create(self, vals_list):

        for vals in vals_list:
            if not vals.get('token'):
                vals['token'] = secrets.token_urlsafe(32)

        return super().create(vals_list)

    def action_regenerate_token(self):
        """Regenerate the token — use when token is compromised."""
        self.ensure_one()
        self.token = secrets.token_urlsafe(32)
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Token Regenerated',
                'message': 'A new token has been generated successfully.',
                'type': 'success',
            }
        }

    def action_revoke(self):
        """Quickly revoke access by setting is_active to False."""
        self.is_active = False

    def action_view_logs(self):
        """Open logs for this token."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f'Logs — {self.name}',
            'res_model': 'api.access.log',
            'view_mode': 'tree,form',
            'domain': [('token_id', '=', self.id)],
        }
