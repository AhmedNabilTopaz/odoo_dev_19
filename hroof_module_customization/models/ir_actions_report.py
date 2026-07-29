import base64
import os
import logging

from odoo import models, api

_logger = logging.getLogger(__name__)

_REPORT_NAME = 'hroof_module_customization.hroof_tax_invoice_document'


class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def _render_qweb_html(self, report_ref, docids, data=None):
        report = self._get_report(report_ref)
        if report.report_name == _REPORT_NAME:
            if not data:
                data = {}

            base_img_dir = os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                'static', 'src', 'img',
            )

            bg_path = os.path.join(base_img_dir, 'background.png')
            if os.path.exists(bg_path):
                with open(bg_path, 'rb') as f:
                    data['background_image_b64'] = base64.b64encode(f.read()).decode()
            else:
                _logger.warning("Background image not found: %s", bg_path)
                data['background_image_b64'] = ''

        return super()._render_qweb_html(report_ref, docids, data)

    @api.model
    def _build_wkhtmltopdf_args(
            self,
            paperformat_id,
            landscape,
            specific_paperformat_args=None,
            set_viewport_size=False):
        command_args = super()._build_wkhtmltopdf_args(
            paperformat_id,
            landscape,
            specific_paperformat_args=specific_paperformat_args,
            set_viewport_size=set_viewport_size,
        )
        if '--disable-local-file-access' in command_args:
            command_args.remove('--disable-local-file-access')
        if '--enable-local-file-access' not in command_args:
            command_args.extend(['--enable-local-file-access'])
        if '--encoding' not in command_args:
            command_args.extend(['--encoding', 'utf-8'])
        return command_args
