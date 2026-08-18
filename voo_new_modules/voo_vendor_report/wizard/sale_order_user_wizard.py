# -*- coding: utf-8 -*-
import logging

from odoo import fields, models, api

_logger = logging.getLogger(__name__)


class INVCurrentReportWizard(models.TransientModel):
    _name = "inv.current.report.wizard"

    product_filter = fields.Selection(
        string="Report Type",
        selection=[
            ('inv', 'Inv Current Stock'),
            ('sale', 'Sales Report'),
            ('purchase', 'Purchase Report'),
            ('po_returns', 'PO Returns Without Credit Note'),
            ('received_po', 'Received PO Without Vendor Bill'),
            ('return', 'Return Report'),
            ('expiry', 'Expiry Report'),
            ('scrap', 'Scrap Report'),
            ('TV','Transient Report'),
        ],
        required=True,
        default='inv'
    )

    def _get_default_date_from(self):
        year = fields.Date.from_string(fields.Date.today()).strftime('%Y-%m')
        return '{}-01'.format(year)

    def _get_default_date_to(self):
        date = fields.Date.from_string(fields.Date.today())
        return date.strftime('%Y') + '-' + date.strftime('%m') + '-' + date.strftime('%d')

    date_from = fields.Date(string='From Date', required=True, default=_get_default_date_from)
    date_to = fields.Date(string='To Date', required=True, default=_get_default_date_to)

    def print_xlsx_report(self):
        """
        To get the date and print the report
        @return: return report
        """
        self.ensure_one()
        data = {'ids': self.env.context.get('active_ids', [])}
        res = self.read()
        res = res and res[0] or {}
        data.update({'form': res})

        if self.product_filter == 'inv':
            report = self.env['ir.actions.report']._get_report_from_name('inv_current_stock_report_xlsx')
        elif self.product_filter == 'sale':
            report = self.env['ir.actions.report']._get_report_from_name('sales_order_report_xlsx')
        elif self.product_filter == 'purchase':
            report = self.env['ir.actions.report']._get_report_from_name('purchase_order_report_xlsx')
        elif self.product_filter == 'po_returns':
            report = self.env['ir.actions.report']._get_report_from_name('po_returns_without_credit_note_xlsx')
        elif self.product_filter == 'received_po':
            report = self.env['ir.actions.report']._get_report_from_name('received_po_without_vendor_bill_xlsx')
        elif self.product_filter == 'return':
            report = self.env['ir.actions.report']._get_report_from_name('return_report_xlsx')
        elif self.product_filter == 'expiry':
            report = self.env['ir.actions.report']._get_report_from_name('expiry_report_xlsx')
        elif self.product_filter == 'scrap':
            report = self.env['ir.actions.report']._get_report_from_name('scrap_report_xlsx')
        elif self.product_filter == 'TV':
            # Make sure this exact string matches the report_name in your XML action
            report = self.env['ir.actions.report']._get_report_from_name('tv_transit_report_xlsx')
        return {
            'data': data,
            'type': 'ir.actions.report',
            'report_name': report.report_name,
            'report_type': report.report_type,
            'report_file': report.report_file,
        }