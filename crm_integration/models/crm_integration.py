from odoo import models, fields

class ResPartner(models.Model):
    # _inherit tells Odoo we want to modify an existing model, not create a new one
    _inherit = 'res.partner'

    # Adding a custom boolean field to track API creations
    created_via_api = fields.Boolean(
        string="Created via API",
        default=False,
        readonly=True,
        help="Check if this contact was created automatically via the REST API."
    )
    crm_customer_code = fields.Char(
        string="CRM Customer Code",
        readonly=1,
        help="Custom identification code provided by the API."
    )


class ResUsers(models.Model):
    _inherit = 'res.users'

    api_token = fields.Char(
        string="API Token",
        readonly=True,
        help="Secure token for API access."
    )

    api_token_expiration = fields.Datetime(
        string="Token Expiration Date",
        readonly=True
    )

