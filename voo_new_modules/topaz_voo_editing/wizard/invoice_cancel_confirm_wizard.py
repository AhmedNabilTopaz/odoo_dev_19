from odoo import api, fields, models, _


class InvoiceCancelConfirmWizard(models.TransientModel):
    _name = 'invoice.cancel.confirm.wizard'
    _description = 'Invoice Cancel Confirmation Wizard'

    move_ids = fields.Many2many(
        'account.move',
        string='Invoices to Cancel',
        required=True,
    )
    is_reset_to_draft = fields.Boolean(
        string='Reset to Draft Mode',
        default=False,
        help="Whether this wizard is triggered by Reset to Draft instead of Cancel.",
    )
    shared_payment_warning = fields.Text(
        string='Warning',
        compute='_compute_shared_payment_warning',
        readonly=True,
    )

    @api.depends('move_ids')
    def _compute_shared_payment_warning(self):
        for wizard in self:
            warnings = []
            warned_payments = self.env['account.payment']
            for move in wizard.move_ids:
                for payment in move._get_reconciled_payments():
                    if payment in warned_payments:
                        continue
                    warned_payments |= payment
                    other_invoices = payment.reconciled_invoice_ids - wizard.move_ids
                    if other_invoices:
                        warnings.append(
                            _("Payment %(payment)s is also reconciled with: %(invoices)s",
                              payment=payment.display_name,
                              invoices=', '.join(other_invoices.mapped('display_name')))
                        )
            wizard.shared_payment_warning = '\n\n'.join(warnings) if warnings else False

    def action_cancel_invoice_and_payment(self):
        self.ensure_one()
        moves = self.move_ids
        payments = moves._get_reconciled_payments()
        if payments:
            payments.action_cancel()
        moves.with_context(skip_payment_cancel_check=True).button_cancel()

    def action_cancel_invoice_only(self):
        self.ensure_one()
        self.move_ids.with_context(skip_payment_cancel_check=True).button_cancel()

    def action_reset_to_draft_and_cancel_payment(self):
        self.ensure_one()
        moves = self.move_ids
        payments = moves._get_reconciled_payments()
        if payments:
            payments.action_cancel()
        moves.with_context(skip_payment_cancel_check=True).button_draft()

    def action_reset_to_draft_only(self):
        self.ensure_one()
        self.move_ids.with_context(skip_payment_cancel_check=True).button_draft()
