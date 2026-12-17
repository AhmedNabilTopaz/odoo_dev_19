from datetime import date, timedelta

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'hroof_invoice_summary')
class TestHroofInvoicePaymentSummary(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.sale_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'sale'),
        ], limit=1)
        cls.bank_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'bank'),
        ], limit=1)
        cls.income_account = cls.env['account.account'].search([
            ('company_ids', 'in', cls.company.id),
            ('account_type', '=', 'income'),
        ], limit=1)
        cls.vat_15 = cls.env['account.tax'].create({
            'name': 'HROOF Test VAT 15%',
            'amount': 15.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
            'company_id': cls.company.id,
        })

    def _create_invoice(self, partner, amount, inv_date, move_type='out_invoice', currency=None, post=True, use_tax=True):
        vals = {
            'move_type': move_type,
            'partner_id': partner.id,
            'company_id': self.company.id,
            'journal_id': self.sale_journal.id,
            'currency_id': (currency or self.company.currency_id).id,
            'invoice_date': inv_date,
            'date': inv_date,
            'invoice_line_ids': [Command.create({
                'name': 'Test Service',
                'account_id': self.income_account.id,
                'quantity': 1.0,
                'price_unit': amount,
                'tax_ids': [Command.set(self.vat_15.ids)] if use_tax else [Command.clear()],
            })],
        }
        if 'einv_sa_delivery_date' in self.env['account.move']._fields:
            vals['einv_sa_delivery_date'] = inv_date
        move = self.env['account.move'].with_company(self.company).create(vals)
        if post:
            move.action_post()
        return move

    def _create_payment(self, partner, amount, pay_date, currency=None, reconcile_with=None):
        payment = self.env['account.payment'].with_company(self.company).create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': partner.id,
            'company_id': self.company.id,
            'journal_id': self.bank_journal.id,
            'currency_id': (currency or self.company.currency_id).id,
            'amount': amount,
            'date': pay_date,
        })
        payment.action_post()
        if reconcile_with:
            lines = (reconcile_with.line_ids + payment.move_id.line_ids).filtered(
                lambda l: l.account_id.account_type == 'asset_receivable' and not l.reconciled
            )
            lines.reconcile()
        return payment

    # 1. Unpaid posted invoice
    def test_01_unpaid_invoice(self):
        partner = self.env['res.partner'].create({'name': 'Inv Unpaid Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1))
        summary = inv.get_hroof_invoice_payment_summary()

        self.assertAlmostEqual(summary['amount_untaxed'], 1000.0, places=2)
        self.assertAlmostEqual(summary['amount_tax'], 150.0, places=2)
        self.assertAlmostEqual(summary['amount_total'], 1150.0, places=2)
        self.assertEqual(summary['payments'], [])
        self.assertAlmostEqual(summary['total_settled'], 0.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], 1150.0, places=2)

        # Unpaid invoice renders the original 3-box totals layout (not the payment summary table)
        html_en, _ = self.env['ir.actions.report'].with_context(lang='en_US')._render_qweb_html(
            'hroof_module_customization.action_hroof_tax_invoice', inv.ids,
        )
        self.assertIn(b'hroof-totals', html_en)
        self.assertNotIn(b'hroof-summary-wrap', html_en)
        self.assertNotIn(b'Amount Due', html_en)

    # 2. Fully paid with single payment
    def test_02_fully_paid_single_payment(self):
        partner = self.env['res.partner'].create({'name': 'Inv Full Paid Customer'})
        inv = self._create_invoice(partner, 11636.80, date(2026, 11, 1))
        self._create_payment(partner, inv.amount_total, date(2026, 11, 11), reconcile_with=inv)

        summary = inv.with_context(lang='en_US').get_hroof_invoice_payment_summary()
        self.assertAlmostEqual(summary['amount_untaxed'], 11636.80, places=2)
        self.assertAlmostEqual(summary['amount_tax'], 1745.52, places=2)
        self.assertAlmostEqual(summary['amount_total'], 13382.32, places=2)
        self.assertEqual(len(summary['payments']), 1)
        self.assertEqual(summary['payments'][0]['label'], 'Paid on 2026-11-11')
        self.assertAlmostEqual(summary['payments'][0]['amount'], 13382.32, places=2)
        self.assertAlmostEqual(summary['amount_due'], 0.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], summary['amount_total'] - summary['total_settled'], places=2)

    # 3. Partially paid invoice
    def test_03_partially_paid_invoice(self):
        partner = self.env['res.partner'].create({'name': 'Inv Partial Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1))  # total 1150
        self._create_payment(partner, 400.0, date(2026, 11, 5), reconcile_with=inv)

        summary = inv.with_context(lang='en_US').get_hroof_invoice_payment_summary()
        self.assertEqual(len(summary['payments']), 1)
        self.assertEqual(summary['payments'][0]['label'], 'Paid on 2026-11-05')
        self.assertAlmostEqual(summary['payments'][0]['amount'], 400.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], 750.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], summary['amount_total'] - summary['total_settled'], places=2)

    # 4. Multiple payments
    def test_04_multiple_payments(self):
        partner = self.env['res.partner'].create({'name': 'Inv MultiPay Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1))  # total 1150
        self._create_payment(partner, 300.0, date(2026, 11, 4), reconcile_with=inv)
        self._create_payment(partner, 500.0, date(2026, 11, 10), reconcile_with=inv)

        summary = inv.with_context(lang='en_US').get_hroof_invoice_payment_summary()
        self.assertEqual(len(summary['payments']), 2)
        self.assertEqual([p['label'] for p in summary['payments']], ['Paid on 2026-11-04', 'Paid on 2026-11-10'])
        self.assertEqual([p['amount'] for p in summary['payments']], [300.0, 500.0])
        self.assertAlmostEqual(summary['amount_due'], 350.0, places=2)

    # 5. Single payment allocated across two invoices
    def test_05_payment_split_across_two_invoices(self):
        partner = self.env['res.partner'].create({'name': 'Inv SplitPay Customer'})
        inv1 = self._create_invoice(partner, 1000.0, date(2026, 11, 1), use_tax=False)
        inv2 = self._create_invoice(partner, 2000.0, date(2026, 11, 2), use_tax=False)
        pay = self._create_payment(partner, 3000.0, date(2026, 11, 8))
        (inv1.line_ids + inv2.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'asset_receivable'
        ).reconcile()

        s1 = inv1.get_hroof_invoice_payment_summary()
        s2 = inv2.get_hroof_invoice_payment_summary()
        # Each invoice shows ONLY its allocated share, NOT 3000.0
        self.assertEqual(len(s1['payments']), 1)
        self.assertAlmostEqual(s1['payments'][0]['amount'], 1000.0, places=2)
        self.assertAlmostEqual(s1['amount_due'], 0.0, places=2)
        self.assertEqual(len(s2['payments']), 1)
        self.assertAlmostEqual(s2['payments'][0]['amount'], 2000.0, places=2)
        self.assertAlmostEqual(s2['amount_due'], 0.0, places=2)

    # 6. Unreconciled payment must NOT appear
    def test_06_unreconciled_payment_excluded(self):
        partner = self.env['res.partner'].create({'name': 'Inv Unreconciled Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1), use_tax=False)
        self._create_payment(partner, 1000.0, date(2026, 11, 5), reconcile_with=None)

        summary = inv.get_hroof_invoice_payment_summary()
        self.assertEqual(summary['payments'], [])
        self.assertAlmostEqual(summary['amount_due'], 1000.0, places=2)

    # 7 & 10. Foreign currency + exchange difference excluded
    def test_07_foreign_currency_and_exchange_difference_excluded(self):
        fx = self.env['res.currency'].search([('id', '!=', self.company.currency_id.id)], limit=1)
        if not fx:
            fx = self.env['res.currency'].create({'name': 'XFX', 'symbol': 'X', 'rounding': 0.01})
        fx.active = True
        self.env['res.currency.rate'].create([
            {'currency_id': fx.id, 'company_id': self.company.id, 'name': date(2026, 11, 1), 'rate': 0.5},
            {'currency_id': fx.id, 'company_id': self.company.id, 'name': date(2026, 11, 10), 'rate': 0.4},
        ])
        partner = self.env['res.partner'].create({'name': 'Inv FX Customer'})
        inv = self._create_invoice(partner, 100.0, date(2026, 11, 1), currency=fx, use_tax=False)
        self._create_payment(partner, 100.0, date(2026, 11, 10), currency=fx, reconcile_with=inv)

        summary = inv.get_hroof_invoice_payment_summary()
        # Exchange difference entry is excluded; payment amount is in invoice currency (100.0)
        self.assertEqual(len(summary['payments']), 1)
        self.assertAlmostEqual(summary['payments'][0]['amount'], 100.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], 0.0, places=2)

    # 8. Credit Note / Reversal labeled as Reversed on, not Paid on
    def test_08_credit_note_reversal(self):
        partner = self.env['res.partner'].create({'name': 'Inv Refund Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1), use_tax=False)
        cn = self._create_invoice(partner, 400.0, date(2026, 11, 6), move_type='out_refund', use_tax=False)
        (inv.line_ids + cn.line_ids).filtered(
            lambda l: l.account_id.account_type == 'asset_receivable'
        ).reconcile()

        summary = inv.with_context(lang='en_US').get_hroof_invoice_payment_summary()
        self.assertEqual(len(summary['payments']), 1)
        self.assertTrue(summary['payments'][0]['is_refund'])
        self.assertEqual(summary['payments'][0]['label'], 'Reversed on 2026-11-06')
        self.assertAlmostEqual(summary['payments'][0]['amount'], 400.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], 600.0, places=2)

    # 9. Draft invoice reports amount_total as amount_due
    def test_09_draft_invoice_amount_due(self):
        partner = self.env['res.partner'].create({'name': 'Inv Draft Customer'})
        inv = self._create_invoice(partner, 1000.0, date(2026, 11, 1), post=False)
        self.assertEqual(inv.state, 'draft')

        summary = inv.get_hroof_invoice_payment_summary()
        self.assertEqual(summary['payments'], [])
        self.assertAlmostEqual(summary['amount_total'], 1150.0, places=2)
        self.assertAlmostEqual(summary['amount_due'], 1150.0, places=2)

    # 11. Report HTML/PDF rendering with many payments (EN & AR)
    def test_10_render_many_payments_en_and_ar(self):
        partner = self.env['res.partner'].create({'name': 'Inv ManyPay Customer'})
        inv = self._create_invoice(partner, 1500.0, date(2026, 11, 1), use_tax=False)
        for i in range(12):
            self._create_payment(partner, 100.0, date(2026, 11, 2) + timedelta(days=i), reconcile_with=inv)

        summary = inv.with_context(lang='en_US').get_hroof_invoice_payment_summary()
        self.assertEqual(len(summary['payments']), 12)
        self.assertAlmostEqual(summary['amount_due'], 300.0, places=2)

        html_en, _ = self.env['ir.actions.report'].with_context(lang='en_US')._render_qweb_html(
            'hroof_module_customization.action_hroof_tax_invoice', inv.ids,
        )
        self.assertIn(b'Invoice Taxable Amount', html_en)
        self.assertIn(b'Paid on 2026-11-02', html_en)
        self.assertIn(b'Amount Due', html_en)

        self.env['res.lang']._activate_lang('ar_001')
        html_ar, _ = self.env['ir.actions.report'].with_context(lang='ar_001')._render_qweb_html(
            'hroof_module_customization.action_hroof_tax_invoice', inv.ids,
        )
        self.assertIn('الإجمالي الخاضع للضريبة'.encode('utf-8'), html_ar)
        self.assertIn('مدفوع في 2026-11-02'.encode('utf-8'), html_ar)
        self.assertIn('المبلغ المستحق'.encode('utf-8'), html_ar)
