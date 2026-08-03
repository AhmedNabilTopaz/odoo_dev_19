
from odoo import models, fields


class ApiAccessLog(models.Model):
    _name = 'api.access.log'
    _description = 'API Access Log'
    _order = 'access_date desc'

    token_id = fields.Many2one(
        'api.access.token',
        string='Token',
        ondelete='set null',
        readonly=True,
    )
    user_id = fields.Many2one(
        'res.users',
        string='User',
        readonly=True,
    )
    endpoint = fields.Char(
        string='Endpoint',
        readonly=True,
    )
    access_date = fields.Datetime(
        string='Access Date',
        default=fields.Datetime.now,
        readonly=True,
    )
    ip_address = fields.Char(
        string='IP Address',
        readonly=True,
    )
    request_params = fields.Text(
        string='Request Parameters',
        readonly=True,
        help='The parameters sent in the request (date_from, date_to, etc.)'
    )
    records_returned = fields.Integer(
        string='Records Returned',
        readonly=True,
        default=0,
    )
    status = fields.Selection(
        selection=[
            ('success', 'Success'),
            ('failed', 'Failed'),
        ],
        string='Status',
        readonly=True,
        default='success',
    )
    error_code = fields.Char(
        string='Error Code',
        readonly=True,
    )
    error_message = fields.Char(
        string='Error Message',
        readonly=True,
    )
