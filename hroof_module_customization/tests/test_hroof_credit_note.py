from datetime import date
from lxml import etree

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'hroof_credit_note')
class TestHroofCreditNote(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.sale_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'sale'),
        ], limit=1)
        cls.income_account = cls.env['account.account'].search([
            ('company_ids', 'in', cls.company.id),
            ('account_type', '=', 'income'),
        ], limit=1)
        cls.vat_15 = cls.env['account.tax'].create({
            'name': 'HROOF CN Test VAT 15%',
            'amount': 15.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
            'company_id': cls.company.id,
        })

    def _create_move(self, partner, move_type, lines_spec, inv_date=date(2026, 12, 14), reversed_entry=None, **extra):
        vals = {
            'move_type': move_type,
            'partner_id': partner.id,
            'company_id': self.company.id,
            'journal_id': self.sale_journal.id,
            'invoice_date': inv_date,
            'date': inv_date,
            'invoice_line_ids': [
                Command.create({
                    'name': desc,
                    'account_id': self.income_account.id,
                    'quantity': qty,
                    'price_unit': price,
                    'tax_ids': [Command.set(self.vat_15.ids)],
                })
                for desc, qty, price in lines_spec
            ],
        }
        if reversed_entry:
            vals['reversed_entry_id'] = reversed_entry.id
            vals.setdefault('ref', f'Reversal of: {reversed_entry.name}')
        elif move_type == 'out_refund':
            vals.setdefault('ref', 'CN-REF-001')
        if move_type == 'out_refund' and 'l10n_sa_reason' in self.env['account.move']._fields:
            vals.setdefault('l10n_sa_reason', 'BR-KSA-17-reason-1')
        if 'einv_sa_delivery_date' in self.env['account.move']._fields:
            vals['einv_sa_delivery_date'] = inv_date
        vals.update(extra)
        move = self.env['account.move'].with_company(self.company).create(vals)
        move.action_post()
        return move

    # 1. Button visibility and report binding domains
    def test_01_button_visibility_and_report_domains(self):
        view = self.env['account.move'].get_view(self.env.ref('account.view_move_form').id, 'form')
        arch = etree.fromstring(view['arch'])

        def _inv(btn_name):
            nodes = arch.xpath(f"//header//button[@name='{btn_name}']")
            self.assertEqual(len(nodes), 1, f"Expected button {btn_name} in header")
            return nodes[0].get('invisible')

        # Invoice buttons visible ONLY on out_invoice
        self.assertEqual(_inv('action_print_hroof_invoice_ar'), "move_type != 'out_invoice'")
        self.assertEqual(_inv('action_print_hroof_invoice_en'), "move_type != 'out_invoice'")
        # Credit Note buttons visible ONLY on out_refund
        self.assertEqual(_inv('action_print_hroof_credit_note_ar'), "move_type != 'out_refund'")
        self.assertEqual(_inv('action_print_hroof_credit_note_en'), "move_type != 'out_refund'")
        # Delivery Note buttons preserved on both out_invoice and out_refund
        self.assertEqual(_inv('action_print_hroof_delivery_note_en'), "move_type not in ('out_invoice','out_refund')")
        self.assertEqual(_inv('action_print_hroof_delivery_note_ar'), "move_type not in ('out_invoice','out_refund')")

        # Report binding domains
        inv_report = self.env.ref('hroof_module_customization.action_hroof_tax_invoice')
        cn_report = self.env.ref('hroof_module_customization.action_hroof_credit_note')
        dn_report = self.env.ref('hroof_module_customization.action_hroof_delivery_note')
        self.assertNotIn('out_refund', inv_report.domain or '')
        self.assertIn('out_refund', cn_report.domain or '')
        self.assertIn('out_refund', dn_report.domain or '')

    # 2. Linked Credit Note with original invoice, editable reason, ZATCA independence, lines, words, QR, deduct/refund
    def test_02_credit_note_full_content_en_and_ar(self):
        partner = self.env['res.partner'].create({'name': 'HROOF CN Customer', 'vat': '310000000000003'})
        orig = self._create_move(partner, 'out_invoice', [('Video production', 1.0, 6500.0)], inv_date=date(2026, 11, 30))
        cn = self._create_move(
            partner,
            'out_refund',
            [
                ('Video production - 30-second social ad (cancelled)', 1.0, 6500.0),
                ('Price adjustment - on-location photography', 1.0, 800.0),
            ],
            inv_date=date(2026, 12, 14),
            reversed_entry=orig,
            hroof_cn_reason='Cancellation of one video and agreed price adjustment',
            hroof_cn_settlement_method='deduct',
        )

        # Ensure hroof_cn_reason is independent from l10n_sa_reason
        if 'l10n_sa_reason' in cn._fields:
            cn.l10n_sa_reason = 'BR-KSA-17-reason-1'
            self.assertEqual(cn.hroof_cn_reason, 'Cancellation of one video and agreed price adjustment')
            self.assertEqual(cn.l10n_sa_reason, 'BR-KSA-17-reason-1')

        # Totals & amount in words
        self.assertAlmostEqual(cn.amount_untaxed, 7300.0, places=2)
        self.assertAlmostEqual(cn.amount_tax, 1095.0, places=2)
        self.assertAlmostEqual(cn.amount_total, 8395.0, places=2)
        words_en = cn.get_hroof_amount_in_words(cn.amount_total, 'en')
        words_ar = cn.get_hroof_amount_in_words(cn.amount_total, 'ar')
        self.assertIn('Eight thousand', words_en)
        self.assertIn('فقط', words_ar)

        # Print actions return dedicated report with proper lang
        act_ar = cn.action_print_hroof_credit_note_ar()
        act_en = cn.action_print_hroof_credit_note_en()
        self.assertEqual(act_ar['report_name'], 'hroof_module_customization.hroof_credit_note_document')
        self.assertEqual(act_en['report_name'], 'hroof_module_customization.hroof_credit_note_document')

        # Render EN HTML & verify sections, original invoice, reason, deduct checkbox, blank sign-off
        html_en, _ = self.env['ir.actions.report'].with_context(lang='en_US')._render_qweb_html(
            'hroof_module_customization.action_hroof_credit_note', cn.ids,
        )
        self.assertIn(b'Credit Note', html_en)
        self.assertIn(orig.name.encode('utf-8'), html_en)
        self.assertIn(b'Cancellation of one video and agreed price adjustment', html_en)
        self.assertEqual(html_en.count(b'cn-chk chk-on'), 1)
        self.assertIn(b'Prepared by', html_en)
        self.assertIn(b'Approved by', html_en)
        # Must NOT auto-fill create_uid or invoice_user_id into Prepared by
        self.assertNotIn(f'>{cn.create_uid.name}<'.encode('utf-8'), html_en)

        # Switch settlement to refund -> must NOT create payments or change residual
        residual_before = cn.amount_residual
        cn.hroof_cn_settlement_method = 'refund'
        self.assertEqual(cn.amount_residual, residual_before)
        html_ar, _ = self.env['ir.actions.report'].with_context(lang='ar_001')._render_qweb_html(
            'hroof_module_customization.action_hroof_credit_note', cn.ids,
        )
        self.assertIn('إشعار دائن'.encode('utf-8'), html_ar)
        self.assertIn('استرداد المبلغ'.encode('utf-8'), html_ar)
        self.assertEqual(html_ar.count(b'cn-chk chk-on'), 1)

        # Render actual PDFs in both EN and AR (force_report_rendering invokes wkhtmltopdf)
        for lang in ('en_US', 'ar_001'):
            pdf_bytes, fmt = self.env['ir.actions.report'].with_context(
                lang=lang, force_report_rendering=True,
            )._render_qweb_pdf(
                'hroof_module_customization.action_hroof_credit_note', cn.ids,
            )
            self.assertEqual(fmt, 'pdf')
            self.assertTrue(pdf_bytes.startswith(b'%PDF-'))

    # 3. Standalone manual Credit Note without original invoice (and unset settlement method)
    def test_03_standalone_manual_credit_note(self):
        partner = self.env['res.partner'].create({'name': 'HROOF Standalone CN Customer'})
        cn = self._create_move(partner, 'out_refund', [('Goodwill adjustment', 1.0, 500.0)])
        self.assertFalse(cn.reversed_entry_id)
        self.assertFalse(cn.hroof_cn_settlement_method)

        html_en, _ = self.env['ir.actions.report'].with_context(lang='en_US')._render_qweb_html(
            'hroof_module_customization.action_hroof_credit_note', cn.ids,
        )
        self.assertIn(b'Credit Note', html_en)
        self.assertNotIn(b'This credit note reduces invoice', html_en)
        # Neither settlement checkbox should be checked when hroof_cn_settlement_method is unset
        self.assertNotIn(b'cn-chk chk-on', html_en)

        html_ar, _ = self.env['ir.actions.report'].with_context(lang='ar_001')._render_qweb_html(
            'hroof_module_customization.action_hroof_credit_note', cn.ids,
        )
        self.assertNotIn(b'cn-chk chk-on', html_ar)

        # Render actual PDFs for standalone Credit Note in both EN and AR
        for lang in ('en_US', 'ar_001'):
            pdf_bytes, fmt = self.env['ir.actions.report'].with_context(
                lang=lang, force_report_rendering=True,
            )._render_qweb_pdf(
                'hroof_module_customization.action_hroof_credit_note', cn.ids,
            )
            self.assertEqual(fmt, 'pdf')
            self.assertTrue(pdf_bytes.startswith(b'%PDF-'))

    # 4. Regression: Normal Invoice & Delivery Note still render cleanly in both languages
    def test_04_invoice_and_delivery_note_non_regression(self):
        partner = self.env['res.partner'].create({'name': 'HROOF Regression Customer'})
        inv = self._create_move(partner, 'out_invoice', [('Service A', 2.0, 500.0)])

        for report_xmlid in (
            'hroof_module_customization.action_hroof_tax_invoice',
            'hroof_module_customization.action_hroof_delivery_note',
        ):
            for lang in ('en_US', 'ar_001'):
                pdf_bytes, fmt = self.env['ir.actions.report'].with_context(
                    lang=lang, force_report_rendering=True,
                )._render_qweb_pdf(
                    report_xmlid, inv.ids,
                )
                self.assertEqual(fmt, 'pdf')
                self.assertTrue(pdf_bytes.startswith(b'%PDF-'))
