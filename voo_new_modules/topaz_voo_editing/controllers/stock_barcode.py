# -*- coding: utf-8 -*-
from odoo import http, fields
from odoo.http import request
from odoo.addons.stock_barcode.controllers.stock_barcode import StockBarcodeController


class TopazStockBarcodeController(StockBarcodeController):

    @http.route('/stock_barcode/get_main_menu_data', type='jsonrpc', auth='user')
    def get_main_menu_data(self):
        user = request.env.user
        groups = {
            'locations': user.has_group('stock.group_stock_multi_locations'),
            'package': user.has_group('stock.group_tracking_lot'),
            'tracking': user.has_group('stock.group_production_lot'),
        }
        quant_count = request.env['stock.quant'].search_count([
            ('user_id', '=', user.id),
            ("company_id", "=", self._get_allowed_company_ids()[0]),
            ("location_id.usage", "in", ["internal", "transit"]),
            ("inventory_date", "<=", fields.Date.context_today(user)),
            ("inventory_quantity_set", "=", False),
        ])
        mute_sound = request.env['ir.config_parameter'].sudo().get_param('stock_barcode.mute_sound_notifications')
        play_sound = bool(not mute_sound or mute_sound == "False")
        return {
            'groups': groups,
            'play_sound': play_sound,
            'quant_count': quant_count,
        }
