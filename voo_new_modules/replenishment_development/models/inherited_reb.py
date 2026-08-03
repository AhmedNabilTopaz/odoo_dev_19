from odoo import fields ,models,api

class inheritedReb(models.Model):
    _inherit = "stock.warehouse.orderpoint"

    quant_on_hand = fields.Float(string="On Hand",
                                 compute="_compute_values",
                                 store = 1)
    quant_forecast = fields.Float(string="Forecast",
                                  compute = "_compute_values",
                                  store = 1)

    @api.depends('route_id','product_id')
    def _compute_values(self):
        for record in self:
            record.quant_on_hand = 0.0
            record.quant_forecast = 0.0

            if not record.route_id or not record.product_id:
                continue

            rules = self.env['stock.rule'].search([
                ('route_id', '=', record.route_id.id),
                ('location_dest_id', '=' , record.location_id.id)
            ])
            source_location = rules.mapped('location_src_id')

            if not source_location:
                continue

            stock_quant = self.env['stock.quant'].search([
                ('location_id', '=', source_location.id),
                ('product_id', '=', record.product_id.id)
            ])

            record.quant_on_hand = sum(stock_quant.mapped('quantity'))

            record.quant_forecast = sum(stock_quant.mapped('quantity')) - sum(stock_quant.mapped('reserved_quantity'))