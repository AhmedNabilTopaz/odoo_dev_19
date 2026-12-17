from datetime import date

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'hroof_statement')
class TestHroofStatementWizard(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.sale_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'sale'),
        ], limit=1)
        cls.purchase_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'purchase'),
        ], limit=1)
        cls.bank_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'bank'),
        ], limit=1)
        cls.income_account = cls.env['account.account'].search([
            ('company_ids', 'in', cls.company.id),
            ('account_type', '=', 'income'),
        ], limit=1)
        cls.expense_account = cls.env['account.account'].search([
            ('company_ids', 'in', cls.company.id),
            ('account_type', '=', 'expense'),
        ], limit=1)

    def _create_move(self, partner, move_type, amount, inv_date, due_date=None, company=None):
        company = company or self.company
        is_sale = move_type in ('out_invoice', 'out_refund')
        journal = self.env['account.journal'].search([
            ('company_id', '=', company.id),
            ('type', '=', 'sale' if is_sale else 'purchase'),
        ], limit=1)
        account = self.env['account.account'].search([
            ('company_ids', 'in', company.id),
            ('account_type', '=', 'income' if is_sale else 'expense'),
        ], limit=1)
        vals = {
            'move_type': move_type,
            'partner_id': partner.id,
            'company_id': company.id,
            'journal_id': journal.id,
            'invoice_date': inv_date,
            'date': inv_date,
            'invoice_date_due': due_date or inv_date,
            'invoice_line_ids': [Command.create({
                'name': f'Test {move_type}',
                'account_id': account.id,
                'quantity': 1.0,
                'price_unit': amount,
                'tax_ids': [Command.clear()],
            })],
        }
        if is_sale and 'einv_sa_delivery_date' in self.env['account.move']._fields:
            vals['einv_sa_delivery_date'] = inv_date
        move = self.env['account.move'].with_company(company).create(vals)
        move.action_post()
        return move

    def _create_payment(self, partner, payment_type, partner_type, amount, pay_date, company=None):
        company = company or self.company
        bank_journal = self.env['account.journal'].search([
            ('company_id', '=', company.id),
            ('type', '=', 'bank'),
        ], limit=1)
        payment = self.env['account.payment'].with_company(company).create({
            'payment_type': payment_type,
            'partner_type': partner_type,
            'partner_id': partner.id,
            'company_id': company.id,
            'journal_id': bank_journal.id,
            'amount': amount,
            'date': pay_date,
        })
        payment.action_post()
        return payment

    def _make_wizard(self, partner, date_from, date_to, company=None):
        company = company or self.company
        return self.env['hroof.statement.wizard'].with_company(company).create({
            'partner_id': partner.id,
            'company_id': company.id,
            'date_from': date_from,
            'date_to': date_to,
        })

    def _get_aged_report_total(self, report_xmlid, partner, date_to):
        """Return standard Odoo Aged Receivable/Payable total for a partner, or None if unavailable."""
        report = self.env.ref(report_xmlid, raise_if_not_found=False)
        if not report:
            return None
        options = report.get_options({
            'date': {'date_to': date_to.isoformat(), 'mode': 'single', 'filter': 'custom'},
            'partner_ids': [partner.commercial_partner_id.id],
            'unfold_all': False,
        })
        lines = report._get_lines(options)
        for line in lines:
            model, model_id = report._get_model_info_from_id(line['id'])
            if model == 'res.partner' and model_id == partner.commercial_partner_id.id:
                return line['columns'][-1]['no_format']
        return 0.0

    # ------------------------------------------------------------------
    # 1. Customer-only partner
    # ------------------------------------------------------------------
    def test_01_customer_only_receivable(self):
        customer = self.env['res.partner'].create({'name': 'HROOF Test Customer'})
        inv = self._create_move(customer, 'out_invoice', 1000.0, date(2026, 2, 10), date(2026, 2, 20))
        pay = self._create_payment(customer, 'inbound', 'customer', 400.0, date(2026, 2, 15))
        (inv.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'asset_receivable'
        ).reconcile()

        wiz = self._make_wizard(customer, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()

        self.assertEqual(wiz.opening_balance, 0.0)
        self.assertEqual(len(wiz.line_ids), 2)
        self.assertEqual(wiz.total_invoiced, 1000.0)
        self.assertEqual(wiz.total_payments, 400.0)
        self.assertEqual(wiz.balance_due, 600.0)
        self.assertEqual(wiz.line_ids.mapped('balance'), [1000.0, 600.0])
        self.assertEqual(wiz.aging_1_30, 600.0)
        self.assertEqual(wiz.aging_total_overdue, 600.0)

        aged_ar = self._get_aged_report_total('account_reports.aged_receivable_report', customer, date(2026, 2, 28))
        if aged_ar is not None:
            self.assertAlmostEqual(wiz.balance_due, aged_ar, places=2)

    # ------------------------------------------------------------------
    # 2. Vendor-only partner
    # ------------------------------------------------------------------
    def test_02_vendor_only_payable(self):
        vendor = self.env['res.partner'].create({'name': 'HROOF Test Vendor'})
        bill = self._create_move(vendor, 'in_invoice', 800.0, date(2026, 2, 5), date(2026, 2, 15))
        pay = self._create_payment(vendor, 'outbound', 'supplier', 300.0, date(2026, 2, 12))
        (bill.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'liability_payable'
        ).reconcile()

        wiz = self._make_wizard(vendor, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()

        self.assertEqual(len(wiz.line_ids), 2)
        self.assertNotEqual(wiz.balance_due, 0.0)
        self.assertEqual(wiz.total_invoiced, 300.0)   # total debit
        self.assertEqual(wiz.total_payments, 800.0)   # total credit
        self.assertEqual(wiz.balance_due, -500.0)
        self.assertEqual(wiz.line_ids.mapped('balance'), [-800.0, -500.0])
        self.assertEqual(wiz.aging_1_30, -500.0)
        self.assertEqual(wiz.aging_total_overdue, -500.0)

        aged_ap = self._get_aged_report_total('account_reports.aged_payable_report', vendor, date(2026, 2, 28))
        if aged_ap is not None:
            # Aged Payable displays payable balances with multiplicator=-1 (positive)
            self.assertAlmostEqual(-wiz.balance_due, aged_ap, places=2)

    # ------------------------------------------------------------------
    # 3, 4, 5. Dual-role partner (combined AR + AP, unified net balance)
    # ------------------------------------------------------------------
    def test_03_dual_role_combined_net_running_balance(self):
        partner = self.env['res.partner'].create({'name': 'HROOF Dual-Role Partner'})
        # Opening entry before period: Receivable +200, Payable -50 => net opening = +150
        self._create_move(partner, 'out_invoice', 200.0, date(2026, 1, 10), date(2026, 1, 20))
        self._create_move(partner, 'in_invoice', 50.0, date(2026, 1, 12), date(2026, 1, 22))

        # Period entries (including equal dates to verify deterministic ordering)
        inv = self._create_move(partner, 'out_invoice', 1000.0, date(2026, 2, 1), date(2026, 2, 15))
        bill = self._create_move(partner, 'in_invoice', 700.0, date(2026, 2, 1), date(2026, 2, 20))
        cust_pay = self._create_payment(partner, 'inbound', 'customer', 250.0, date(2026, 2, 10))
        vend_pay = self._create_payment(partner, 'outbound', 'supplier', 100.0, date(2026, 2, 12))

        wiz = self._make_wizard(partner, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()

        # Opening = 200 - 50 = 150
        self.assertEqual(wiz.opening_balance, 150.0)
        # All 4 period transactions appear in ONE statement in deterministic (date, move.id) order
        self.assertEqual(len(wiz.line_ids), 4)
        self.assertEqual(
            wiz.line_ids.mapped('reference'),
            [inv.name, bill.name, cust_pay.move_id.name, vend_pay.move_id.name],
        )
        # Verify actual debit/credit preserved (no sign inversion on payable)
        self.assertEqual(wiz.line_ids[0].debit, 1000.0)
        self.assertEqual(wiz.line_ids[0].credit, 0.0)
        self.assertEqual(wiz.line_ids[1].debit, 0.0)
        self.assertEqual(wiz.line_ids[1].credit, 700.0)
        self.assertEqual(wiz.line_ids[2].debit, 0.0)
        self.assertEqual(wiz.line_ids[2].credit, 250.0)
        self.assertEqual(wiz.line_ids[3].debit, 100.0)
        self.assertEqual(wiz.line_ids[3].credit, 0.0)
        # Unified running balance: 150 -> +1000=1150 -> -700=450 -> -250=200 -> +100=300
        self.assertEqual(wiz.line_ids.mapped('balance'), [1150.0, 450.0, 200.0, 300.0])
        self.assertEqual(wiz.total_invoiced, 1100.0)
        self.assertEqual(wiz.total_payments, 950.0)
        self.assertEqual(wiz.balance_due, 300.0)
        # Aging total equals balance_due (net open AR + AP)
        aging_sum = (
            wiz.aging_not_due + wiz.aging_1_30 + wiz.aging_31_60
            + wiz.aging_61_90 + wiz.aging_over_90
        )
        self.assertAlmostEqual(aging_sum, wiz.balance_due, places=2)

    # ------------------------------------------------------------------
    # 6. Child contact resolves commercial partner without duplicates
    # ------------------------------------------------------------------
    def test_04_child_contact_commercial_partner(self):
        parent = self.env['res.partner'].create({'name': 'HROOF Parent Corp', 'is_company': True})
        child = self.env['res.partner'].create({'name': 'HROOF Child Contact', 'parent_id': parent.id})
        self._create_move(child, 'out_invoice', 500.0, date(2026, 2, 5))
        self._create_move(parent, 'in_invoice', 200.0, date(2026, 2, 6))

        action = child.action_open_statement_wizard()
        self.assertEqual(action['context']['default_partner_id'], parent.id)

        # Even if wizard is created directly with the child contact, it resolves commercial_partner_id
        wiz = self._make_wizard(child, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()
        self.assertEqual(len(wiz.line_ids), 2)
        self.assertEqual(wiz.balance_due, 300.0)

    # ------------------------------------------------------------------
    # 7. Historical cutoff ignores reconciliations dated after date_to
    # ------------------------------------------------------------------
    def test_05_historical_cutoff_post_date_reconciliation(self):
        vendor = self.env['res.partner'].create({'name': 'HROOF Cutoff Vendor'})
        bill = self._create_move(vendor, 'in_invoice', 1200.0, date(2026, 2, 5), date(2026, 2, 10))
        # Fully paid AFTER date_to (2026-02-28)
        pay = self._create_payment(vendor, 'outbound', 'supplier', 1200.0, date(2026, 3, 10))
        (bill.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'liability_payable'
        ).reconcile()

        # Verify bill is currently fully reconciled
        payable_aml = bill.line_ids.filtered(lambda l: l.account_id.account_type == 'liability_payable')
        self.assertTrue(payable_aml.reconciled)

        # Statement as of 2026-02-28 must still show -1200 open in aging
        wiz = self._make_wizard(vendor, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()
        self.assertEqual(wiz.balance_due, -1200.0)
        self.assertEqual(wiz.aging_1_30, -1200.0)
        self.assertEqual(wiz.aging_total_overdue, -1200.0)

    # ------------------------------------------------------------------
    # 8. Due date equal to date_to is NOT overdue
    # ------------------------------------------------------------------
    def test_06_due_date_equals_date_to_not_overdue(self):
        customer = self.env['res.partner'].create({'name': 'HROOF Boundary Customer'})
        self._create_move(customer, 'out_invoice', 450.0, date(2026, 2, 1), due_date=date(2026, 2, 28))

        wiz = self._make_wizard(customer, date(2026, 2, 1), date(2026, 2, 28))
        wiz._prepare_statement()

        self.assertEqual(wiz.aging_not_due, 450.0)
        self.assertEqual(wiz.aging_1_30, 0.0)
        self.assertEqual(wiz.aging_total_overdue, 0.0)

    # ------------------------------------------------------------------
    # 9 & 11. Arabic and English descriptions + QWeb report rendering
    # ------------------------------------------------------------------
    def test_07_ar_en_descriptions_and_report_rendering(self):
        partner = self.env['res.partner'].create({'name': 'HROOF Bilingual Partner'})
        self._create_move(partner, 'out_invoice', 600.0, date(2026, 2, 2))
        self._create_move(partner, 'in_invoice', 300.0, date(2026, 2, 3))
        self._create_payment(partner, 'inbound', 'customer', 100.0, date(2026, 2, 4))
        self._create_payment(partner, 'outbound', 'supplier', 50.0, date(2026, 2, 5))

        wiz = self._make_wizard(partner, date(2026, 2, 1), date(2026, 2, 28))

        # English print
        en_action = wiz.action_print_hroof_statement_en()
        self.assertEqual(en_action['report_name'], 'hroof_module_customization.hroof_statement_document')
        self.assertEqual(
            wiz.line_ids.mapped('description'),
            ['Customer invoice', 'Vendor bill', 'Payment received', 'Payment sent'],
        )
        html_en, _ = self.env['ir.actions.report'].with_context(lang='en_US')._render_qweb_html(
            'hroof_module_customization.action_hroof_statement', wiz.ids,
        )
        self.assertIn(b'Statement of Account', html_en)
        self.assertIn(b'Payment sent', html_en)
        self.assertIn(b'Total Debit', html_en)
        self.assertIn(b'Total Credit', html_en)

        # Activate ar_001 so real Arabic code/PO translations are verified
        self.env['res.lang']._activate_lang('ar_001')
        ar_action = wiz.action_print_hroof_statement_ar()
        self.assertEqual(ar_action['context'].get('lang'), 'ar_001')
        self.assertEqual(
            wiz.line_ids.mapped('description'),
            ['فاتورة عميل', 'فاتورة مورد', 'دفعة مستلمة', 'دفعة صادرة'],
        )
        html_ar, _ = self.env['ir.actions.report'].with_context(lang='ar_001')._render_qweb_html(
            'hroof_module_customization.action_hroof_statement', wiz.ids,
        )
        self.assertIn(b'dir="rtl"', html_ar)
        self.assertIn('إجمالي المدين'.encode('utf-8'), html_ar)
        self.assertIn('إجمالي الدائن'.encode('utf-8'), html_ar)

    # ------------------------------------------------------------------
    # 10. Company isolation
    # ------------------------------------------------------------------
    def test_08_company_isolation(self):
        other_company = self.env['res.company'].search([('id', '!=', self.company.id)], limit=1)
        if not other_company:
            other_company = self.env['res.company'].create({'name': 'HROOF Other Company'})
        other_sale = self.env['account.journal'].search([
            ('company_id', '=', other_company.id),
            ('type', '=', 'sale'),
        ], limit=1)
        other_income = self.env['account.account'].search([
            ('company_ids', 'in', other_company.id),
            ('account_type', '=', 'income'),
        ], limit=1)
        if not (other_sale and other_income):
            self.skipTest("Second company has no chart of accounts installed.")

        partner = self.env['res.partner'].create({'name': 'HROOF MultiCompany Partner'})
        self._create_move(partner, 'out_invoice', 500.0, date(2026, 2, 5), company=self.company)
        self._create_move(partner, 'out_invoice', 999.0, date(2026, 2, 6), company=other_company)

        wiz = self._make_wizard(partner, date(2026, 2, 1), date(2026, 2, 28), company=self.company)
        wiz._prepare_statement()

        self.assertEqual(len(wiz.line_ids), 1)
        self.assertEqual(wiz.balance_due, 500.0)

    # ------------------------------------------------------------------
    # 12. Subsidiary company isolation (commercial_partner_id boundary)
    # ------------------------------------------------------------------
    def test_09_subsidiary_company_isolation(self):
        Partner = self.env['res.partner']
        holding = Partner.create({'name': 'HROOF Holding Co', 'is_company': True})
        subsidiary = Partner.create({
            'name': 'HROOF Subsidiary Co',
            'is_company': True,
            'parent_id': holding.id,
        })
        holding_contact = Partner.create({
            'name': 'Holding Individual Contact',
            'is_company': False,
            'parent_id': holding.id,
        })
        sub_contact = Partner.create({
            'name': 'Subsidiary Individual Contact',
            'is_company': False,
            'parent_id': subsidiary.id,
        })

        # Sanity check Odoo commercial_partner_id hierarchy
        self.assertEqual(holding.commercial_partner_id, holding)
        self.assertEqual(holding_contact.commercial_partner_id, holding)
        self.assertEqual(subsidiary.commercial_partner_id, subsidiary)
        self.assertEqual(sub_contact.commercial_partner_id, subsidiary)

        # Entries for HoldingCo & its ordinary contact
        self._create_move(holding, 'out_invoice', 1000.0, date(2026, 2, 2))
        self._create_move(holding_contact, 'in_invoice', 250.0, date(2026, 2, 3))
        # Entries for separate Subsidiary & its ordinary contact (must NOT leak into HoldingCo)
        self._create_move(subsidiary, 'out_invoice', 4000.0, date(2026, 2, 4))
        self._create_move(sub_contact, 'in_invoice', 900.0, date(2026, 2, 5))

        wiz_holding = self._make_wizard(holding, date(2026, 2, 1), date(2026, 2, 28))
        wiz_holding._prepare_statement()
        self.assertEqual(len(wiz_holding.line_ids), 2)
        self.assertEqual(wiz_holding.total_invoiced, 1000.0)
        self.assertEqual(wiz_holding.total_payments, 250.0)
        self.assertEqual(wiz_holding.balance_due, 750.0)

        wiz_sub = self._make_wizard(subsidiary, date(2026, 2, 1), date(2026, 2, 28))
        wiz_sub._prepare_statement()
        self.assertEqual(len(wiz_sub.line_ids), 2)
        self.assertEqual(wiz_sub.total_invoiced, 4000.0)
        self.assertEqual(wiz_sub.total_payments, 900.0)
        self.assertEqual(wiz_sub.balance_due, 3100.0)

    # ------------------------------------------------------------------
    # 13. Pre-cutoff invoice & payment reconciled after cutoff (max_date policy)
    # ------------------------------------------------------------------
    def test_10_pre_cutoff_invoice_and_payment_reconciled_after_cutoff(self):
        customer = self.env['res.partner'].create({'name': 'HROOF Accrual Cutoff Customer'})
        inv = self._create_move(customer, 'out_invoice', 1000.0, date(2026, 1, 10), date(2026, 1, 15))
        pay = self._create_payment(customer, 'inbound', 'customer', 1000.0, date(2026, 1, 20))
        # Reconcile now (simulating reconciliation performed after cutoff 2026-01-31)
        ar_lines = (inv.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'asset_receivable'
        )
        ar_lines.reconcile()

        partials = ar_lines.matched_credit_ids | ar_lines.matched_debit_ids
        self.assertTrue(partials)
        self.assertEqual(partials[0].max_date, date(2026, 1, 20))

        # Per approved Odoo Standard Accrual Cutoff (max_date <= date_to),
        # both entries dated before 2026-01-31 are settled as of 2026-01-31.
        wiz = self._make_wizard(customer, date(2026, 1, 1), date(2026, 1, 31))
        wiz._prepare_statement()
        self.assertEqual(wiz.balance_due, 0.0)
        self.assertEqual(wiz.aging_not_due, 0.0)
        self.assertEqual(wiz.aging_1_30, 0.0)
        self.assertEqual(wiz.aging_total_overdue, 0.0)

        aged_ar = self._get_aged_report_total('account_reports.aged_receivable_report', customer, date(2026, 1, 31))
        if aged_ar is not None:
            self.assertAlmostEqual(wiz.balance_due, aged_ar, places=2)

    # ------------------------------------------------------------------
    # 14. Foreign-currency invoice & payment with exchange difference
    # ------------------------------------------------------------------
    def test_11_foreign_currency_with_exchange_difference(self):
        foreign_currency = self.env['res.currency'].search([
            ('id', '!=', self.company.currency_id.id),
        ], limit=1)
        if not foreign_currency:
            foreign_currency = self.env['res.currency'].create({
                'name': 'XTS',
                'symbol': 'X',
                'rounding': 0.01,
            })
        foreign_currency.active = True
        self.env['res.currency.rate'].create([
            {
                'currency_id': foreign_currency.id,
                'company_id': self.company.id,
                'name': date(2026, 1, 10),
                'rate': 0.5,   # 1 foreign = 2.0 company currency
            },
            {
                'currency_id': foreign_currency.id,
                'company_id': self.company.id,
                'name': date(2026, 1, 20),
                'rate': 0.4,   # 1 foreign = 2.5 company currency
            },
        ])

        customer = self.env['res.partner'].create({'name': 'HROOF FX Customer'})
        inv_vals = {
            'move_type': 'out_invoice',
            'partner_id': customer.id,
            'company_id': self.company.id,
            'journal_id': self.sale_journal.id,
            'currency_id': foreign_currency.id,
            'invoice_date': date(2026, 1, 10),
            'date': date(2026, 1, 10),
            'invoice_date_due': date(2026, 1, 12),
            'invoice_line_ids': [Command.create({
                'name': 'FX Service',
                'account_id': self.income_account.id,
                'quantity': 1.0,
                'price_unit': 100.0,  # 200.0 in company currency
                'tax_ids': [Command.clear()],
            })],
        }
        if 'einv_sa_delivery_date' in self.env['account.move']._fields:
            inv_vals['einv_sa_delivery_date'] = date(2026, 1, 10)
        inv = self.env['account.move'].with_company(self.company).create(inv_vals)
        inv.action_post()

        pay = self.env['account.payment'].with_company(self.company).create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': customer.id,
            'company_id': self.company.id,
            'journal_id': self.bank_journal.id,
            'currency_id': foreign_currency.id,
            'amount': 100.0,  # 250.0 in company currency
            'date': date(2026, 1, 20),
        })
        pay.action_post()

        ar_lines = (inv.line_ids + pay.move_id.line_ids).filtered(
            lambda l: l.account_id.account_type == 'asset_receivable'
        )
        ar_lines.reconcile()

        # Verify exchange difference move was generated
        partials = ar_lines.matched_credit_ids | ar_lines.matched_debit_ids
        self.assertTrue(any(partials.mapped('exchange_move_id')))

        # Cutoff 2026-01-15 (between invoice and payment): invoice still open at 200.0 company currency
        wiz_mid = self._make_wizard(customer, date(2026, 1, 1), date(2026, 1, 15))
        wiz_mid._prepare_statement()
        self.assertAlmostEqual(wiz_mid.balance_due, 200.0, places=2)
        self.assertAlmostEqual(wiz_mid.aging_1_30, 200.0, places=2)

        # Cutoff 2026-01-31 (after payment & exchange diff): net balance and aging are both 0.0
        wiz_end = self._make_wizard(customer, date(2026, 1, 1), date(2026, 1, 31))
        wiz_end._prepare_statement()
        self.assertAlmostEqual(wiz_end.balance_due, 0.0, places=2)
        aging_sum = (
            wiz_end.aging_not_due + wiz_end.aging_1_30 + wiz_end.aging_31_60
            + wiz_end.aging_61_90 + wiz_end.aging_over_90
        )
        self.assertAlmostEqual(aging_sum, 0.0, places=2)
