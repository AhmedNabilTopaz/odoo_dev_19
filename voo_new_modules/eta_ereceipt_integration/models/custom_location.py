from odoo import models, fields, api


class CustomLocationLine(models.Model):
    _name = 'custom.location.line'
    _description = 'ETA Location & Device Mapping'
    _order = 'branch_code, location_code'

    company_id = fields.Many2one(
        'res.company',
        required=True,
        default=lambda self: self.env.company
    )

    # The Odoo warehouse/location making the sale
    location_id = fields.Many2one(
        'stock.location',
        string="Odoo Stock Location",
        domain="[('usage', '=', 'internal')]",
        required=True
    )

    # ETA Requirements
    branch_code = fields.Char(string="ETA Branch Code", required=True, help="e.g., 0 for main branch")
    location_code = fields.Char(string="ETA Device/Software Serial", required=True, help="Your software endpoint ID")

    is_default = fields.Boolean(string="Is Default Endpoint?", help="Check this if this is your main online store")
    notes = fields.Text(string="Notes")

    # --- Logic to ensure only ONE default location exists per company ---
    def _unset_other_defaults(self):
        others = self.search([
            ('company_id', '=', self.company_id.id),
            ('id', '!=', self.id),
            ('is_default', '=', True)
        ])
        others.write({'is_default': False})

    def write(self, vals):
        res = super().write(vals)
        for rec in self:
            if vals.get('is_default') and rec.is_default:
                rec._unset_other_defaults()
        return res

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:
            if record.is_default:
                record._unset_other_defaults()
        return records


# We add a link to the Company model so it's easy to manage
class ResCompany(models.Model):
    _inherit = 'res.company'

    eta_location_line_ids = fields.One2many(
        'custom.location.line',
        'company_id',
        string="ETA Locations"
    )


# We expose it to the Accounting Settings menu
class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    eta_location_line_ids = fields.One2many(
        related='company_id.eta_location_line_ids',
        readonly=False,
        string="ETA Location Mappings"
    )