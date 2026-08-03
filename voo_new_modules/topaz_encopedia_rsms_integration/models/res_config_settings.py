
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    rsms_integration_user_id = fields.Many2one(
        'res.users',
        string='RSMS Integration User',
        config_parameter='topaz_encopedia_rsms_integration.rsms_integration_user_id',
        help='Logged-in portal users will receive tokens linked to this internal user.',
    )
