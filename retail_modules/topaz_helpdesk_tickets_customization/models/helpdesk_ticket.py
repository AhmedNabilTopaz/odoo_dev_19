from odoo import models, fields


class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    branch = fields.Char()
    source_id = fields.Many2one('utm.source')
    line_ids = fields.One2many('helpdesk.ticket.line','ticket_id')