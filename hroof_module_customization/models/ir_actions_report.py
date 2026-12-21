import base64
import io
import os
import logging

from odoo import models, api

_logger = logging.getLogger(__name__)

_REPORT_NAME = 'hroof_module_customization.hroof_tax_invoice_document'
_STATEMENT_REPORT_NAME = 'hroof_module_customization.hroof_statement_document'
_PO_REPORT_NAME = 'hroof_module_customization.hroof_po_document'
_QUOTATION_REPORT_NAME = 'hroof_module_customization.hroof_quotation_document'
_RECEIPT_REPORT_NAME = 'hroof_module_customization.hroof_work_receipt_document'
_CONFIRMATION_REPORT_NAME = 'hroof_module_customization.hroof_balance_confirmation_document'
_DELIVERY_NOTE_REPORT_NAME = 'hroof_module_customization.hroof_delivery_note_document'
_CREDIT_NOTE_REPORT_NAME = 'hroof_module_customization.hroof_credit_note_document'
_WATERMARK_REPORTS = (_REPORT_NAME, _STATEMENT_REPORT_NAME, _PO_REPORT_NAME, _RECEIPT_REPORT_NAME,
                      _CONFIRMATION_REPORT_NAME, _DELIVERY_NOTE_REPORT_NAME, _CREDIT_NOTE_REPORT_NAME)
_HROOF_REPORTS = _WATERMARK_REPORTS + (_QUOTATION_REPORT_NAME,)
_STAMP_REPORTS = (_QUOTATION_REPORT_NAME, _STATEMENT_REPORT_NAME)


class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def _render_qweb_html(self, report_ref, docids, data=None):
        report = self._get_report(report_ref)
        base_img_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            'static', 'src', 'img',
        )
        if report.report_name in _HROOF_REPORTS:
            # All custom HROOF reports follow the requested/user language:
            # Arabic users get an RTL Arabic document, English prints get an
            # LTR English document with cached dynamic Arabic->English translation.
            lang = self.env.context.get('lang') or self.env.user.lang or 'en_US'
            ctx = {'lang': lang}
            if not lang.startswith('ar') and 'hroof_tr_memo' not in self.env.context:
                ctx['hroof_tr_memo'] = {}
            self = self.with_context(**ctx)

        if report.report_name in _WATERMARK_REPORTS:
            if not data:
                data = {}

            bg_path = os.path.join(base_img_dir, 'background.png')
            if os.path.exists(bg_path):
                with open(bg_path, 'rb') as f:
                    data['background_image_b64'] = base64.b64encode(f.read()).decode()
            else:
                _logger.warning("Background image not found: %s", bg_path)
                data['background_image_b64'] = ''

        if report.report_name in _STAMP_REPORTS:
            if not data:
                data = {}
            stamp_path = os.path.join(base_img_dir, 'stamp.jpeg')
            if os.path.exists(stamp_path):
                with open(stamp_path, 'rb') as f:
                    data['stamp_image_b64'] = base64.b64encode(f.read()).decode()
            else:
                _logger.warning("Stamp image not found: %s", stamp_path)
                data['stamp_image_b64'] = ''

        return super()._render_qweb_html(report_ref, docids, data)

    def _render_qweb_pdf(self, report_ref, res_ids=None, data=None):
        result = super()._render_qweb_pdf(report_ref, res_ids=res_ids, data=data)
        if self._get_report(report_ref).report_name in _WATERMARK_REPORTS and result[1] == 'pdf':
            return (self._add_watermark_to_pdf(result[0]), 'pdf')
        return result

    def _add_watermark_to_pdf(self, pdf_content):
        from PIL import Image
        from reportlab.lib.utils import ImageReader
        from reportlab.pdfgen import canvas
        from odoo.tools.pdf import PdfFileReader, PdfFileWriter

        base_img_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            'static', 'src', 'img',
        )
        watermark_path = os.path.join(base_img_dir, 'background.png')
        if not os.path.exists(watermark_path):
            return pdf_content

        with Image.open(watermark_path) as img:
            img_w, img_h = img.size

        old_pdf = PdfFileReader(io.BytesIO(pdf_content), strict=False)
        new_pdf = PdfFileWriter()

        for p in range(old_pdf.getNumPages()):
            page = old_pdf.getPage(p)
            page_w = float(abs(page.mediaBox.getWidth()))
            page_h = float(abs(page.mediaBox.getHeight()))

            target_w = page_w * 0.6
            target_h = target_w * (img_h / img_w)
            x = page_w * 0.1
            y = min(page_h * 0.6 - target_h, page_h - target_h)

            packet = io.BytesIO()
            can = canvas.Canvas(packet, pagesize=(page_w, page_h))
            can.setFillAlpha(0.2)
            can.drawImage(
                ImageReader(watermark_path),
                x, y,
                width=target_w,
                height=target_h,
                mask='auto',
            )
            can.showPage()
            can.save()

            watermark_pdf = PdfFileReader(packet, strict=False)
            new_page = old_pdf.getPage(p)
            if '/Annots' in new_page:
                del new_page['/Annots']
            new_page.mergePage(watermark_pdf.getPage(0))
            new_pdf.addPage(new_page)

        output = io.BytesIO()
        new_pdf.write(output)
        return output.getvalue()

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
