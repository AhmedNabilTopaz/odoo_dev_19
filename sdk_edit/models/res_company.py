from odoo import models, fields, api


class ResCompany(models.Model):
    _inherit = 'res.company'

    new_mobile_field = fields.Char()
