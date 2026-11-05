from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    hroof_short_address = fields.Char(
        string="Short Address (National Address)",
        help="Saudi national short address printed in the footer of the HROOF "
             "reports (for example RARA7438).",
    )

    # ------------------------------------------------------------------
    # Balance confirmation (مصادقة رصيد) defaults
    # ------------------------------------------------------------------
    hroof_address_ar = fields.Char(
        string="Arabic Address",
        help="Company address printed on Arabic reports (e.g. the balance "
             "confirmation). The standard address is used when empty.",
    )
    hroof_audit_firm_name = fields.Char(string="Audit Firm")
    hroof_audit_partner_name = fields.Char(string="Audit Partner / Manager")
    hroof_audit_address = fields.Char(string="Auditor Address")
    hroof_audit_email = fields.Char(string="Auditor Email")
    hroof_audit_phone = fields.Char(string="Auditor Phone")
    hroof_audit_reply_days = fields.Integer(string="Confirmation Reply Days", default=10)
    hroof_bc_signatory_name = fields.Char(
        string="Confirmation Signatory",
        help="Name printed in the 'Authorized by' box of balance confirmations.",
    )
