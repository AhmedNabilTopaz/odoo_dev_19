# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StockQuant(models.Model):
    _inherit = "stock.quant"

    user_id = fields.Many2one(
        'res.users',
        string='Assigned To',
        index=True,
    )

    barcode = fields.Char(
        string='Barcode',
        compute='_compute_barcode',
        store=True,
    )
    product_tags = fields.Many2many(
        comodel_name='product.tag',
        string='Product Tags',
        # compute='_compute_product_tags',
        store=True,
    )
    status_topaz = fields.Selection(
        selection=[('enabled', 'Enabled'), ('disabled', 'Disabled')],
        string="Status",
        compute='_compute_status_topaz',
        store=True,
    )
    vendor_ids = fields.Many2many(
        comodel_name='res.partner',
        string="Vendors",
        # compute='_compute_vendor_ids', 
        store=True,
    )

    @api.depends('product_id.product_tmpl_id.product_tag_ids')
    def _compute_product_tags(self):
        for record in self:
            if record.product_id and record.product_id.product_tmpl_id:
                record.product_tags = record.product_id.product_tmpl_id.product_tag_ids
            else:
                record.product_tags = [(5, 0, 0)]

    @api.depends('product_id.product_tmpl_id.barcode')
    def _compute_barcode(self):
        for record in self:
            record.barcode = record.product_id.product_tmpl_id.barcode or ''

    @api.depends('product_id.product_tmpl_id.status_topaz')
    def _compute_status_topaz(self):
        for record in self:
            record.status_topaz = record.product_id.status_topaz or 'enabled'

    @api.depends('product_id.product_tmpl_id.seller_ids.partner_id')
    def _compute_vendor_ids(self):
        for record in self:
            sellers = record.product_id.seller_ids
            partners = sellers.mapped('partner_id')
            record.vendor_ids = [(6, 0, partners.ids)] if partners else [(5, 0, 0)]

    def _get_stock_barcode_data(self):
        locations = self.env['stock.location']
        company_id = self.env.company.id
        package_types = self.env['stock.package.type']
        valid_quants = self
        if not self:  # `self` is an empty recordset when we open the inventory adjustment.
            warehouse_location = self.env['stock.warehouse'].search([('company_id', '=', company_id)], limit=1).lot_stock_id
            quant_locations = self.env['stock.location']
            if self.env.user.has_group('stock.group_stock_multi_locations'):
                quant_locations = self.env['stock.location'].search([
                    ('usage', 'in', ['internal', 'transit']),
                    ('company_id', '=', company_id),
                ], order='id')
            else:
                quant_locations = warehouse_location
            valid_quants = self.env['stock.quant'].search([
                ('user_id', '=', self.env.user.id),
                ('location_id', 'in', quant_locations.ids),
                ('inventory_date', '<=', fields.Date.today()),
            ])
            locations = warehouse_location.child_internal_location_ids | valid_quants.location_id
            if self.env.user.has_group('stock.group_tracking_lot'):
                package_types = package_types.search([])

        data = valid_quants.with_context(display_default_code=False, barcode_view=True).get_stock_barcode_data_records()
        if locations:
            data["records"]["stock.location"] = locations.read(locations._get_fields_stock_barcode(), load=False)
        if package_types:
            data["records"]["stock.package.type"] = package_types.read(package_types._get_fields_stock_barcode(), load=False)
        data['line_view_id'] = self.env.ref('stock_barcode.stock_quant_barcode').id
        return data
