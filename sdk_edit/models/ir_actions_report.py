from odoo import models
from PyPDF2 import PdfReader
from io import BytesIO


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _render_qweb_pdf(self, report_ref, res_ids=None, data=None):

        # Only Sales Quotation / Order
        if report_ref != "sdk_edit.report_sdk_quotation":
            return super()._render_qweb_pdf(report_ref, res_ids, data=data)

        pdf_content, content_type = super()._render_qweb_pdf(
            report_ref, res_ids=res_ids, data=data
        )

        # Count pages
        reader = PdfReader(BytesIO(pdf_content))
        page_count = len(reader.pages)
        data['page_count']=page_count
        return super()._render_qweb_pdf(report_ref, res_ids, data=data)