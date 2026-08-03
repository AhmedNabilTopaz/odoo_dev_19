
from odoo import api, fields, models


class RsmsMapping(models.Model):
    _name = 'rsms.branch.mapping'
    _description = 'RSMS Mapping'

    name = fields.Char(string='Customer Name', required=True)

    analytic_prefix = fields.Char(
        string='Analytic Prefix',
        required=True,
        size=2,
        help='First digit used to identify analytic accounts for this branch.'
    )
    active = fields.Boolean(default=True)

    user_id = fields.Many2one(
        'res.users',
        string='User',
        ondelete='set null'
    )