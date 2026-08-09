from odoo import models, fields


class HelpdeskTicketLine(models.Model):
    _name = 'helpdesk.ticket.line'
    _description = 'Helpdesk Ticket Line'

    ticket_id = fields.Many2one('helpdesk.ticket')
    product_id = fields.Many2one('product.product')
    lot_id = fields.Many2one('stock.lot')
    model = fields.Char()
    problem_description= fields.Char()
    status = fields.Char()