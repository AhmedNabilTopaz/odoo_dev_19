from datetime import date
from unittest.mock import patch

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'hroof_dynamic_translation')
class TestHroofDynamicTranslation(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.service = cls.env['hroof.translation.service']
        cls.Cache = cls.env['hroof.translation.cache']
        cls.Glossary = cls.env['hroof.translation.glossary']
        cls.Report = cls.env['ir.actions.report']

        cls.sale_journal = cls.env['account.journal'].search([
            ('company_id', '=', cls.company.id),
            ('type', '=', 'sale'),
        ], limit=1)
        cls.income_account = cls.env['account.account'].search([
            ('company_ids', 'in', cls.company.id),
            ('account_type', '=', 'income'),
        ], limit=1)
        cls.vat_15 = cls.env['account.tax'].create({
            'name': 'HROOF TR Test VAT 15%',
            'amount': 15.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
            'company_id': cls.company.id,
        })
        cls.product = cls.env['product.product'].create({
            'name': 'خدمة تصميم إعلاني',
            'type': 'service',
            'list_price': 1000.0,
            'standard_price': 500.0,
        })
        cls.payment_term = cls.env['account.payment.term'].create({
            'name': 'الدفع خلال 30 يوماً من تاريخ الفاتورة',
        })

    def _mock_google(self, mapping=None, side_effect=None):
        """Return a patch context for primary provider (_call_mymemory_api)."""
        mapping = mapping or {}

        def _fake(self_svc, text, source_lang='ar', target_lang='en', timeout=4.0):
            if side_effect is not None:
                raise side_effect
            if text in mapping:
                return mapping[text]
            # Deterministic synthetic English translation preserving placeholders
            return f'EN({text})'

        return patch.object(
            type(self.service), '_call_mymemory_api', autospec=True, side_effect=_fake,
        )

    # 1. Arabic detection
    def test_01_arabic_detection(self):
        self.assertTrue(self.service.contains_arabic('القاهرة'))
        self.assertTrue(self.service.contains_arabic('حملة Instagram Q4'))
        self.assertFalse(self.service.contains_arabic(''))
        self.assertFalse(self.service.contains_arabic(False))
        self.assertFalse(self.service.contains_arabic(None))
        self.assertFalse(self.service.contains_arabic(12345))
        self.assertFalse(self.service.contains_arabic('Mohamed Mohsen'))
        # Arabic-Indic digits only must NOT trigger translation
        self.assertFalse(self.service.contains_arabic('١٢٣٤٥'))

    # 2. English text bypass (zero provider calls)
    def test_02_english_text_bypass(self):
        with self._mock_google() as mock_call:
            res = self.service.translate_text('Video Production Services Q4 2026')
        self.assertEqual(res, 'Video Production Services Q4 2026')
        mock_call.assert_not_called()

    # 3. Numeric-only and structured ID bypass
    def test_03_numeric_and_id_bypass(self):
        with self._mock_google() as mock_call:
            for val in ('12,500.50', '310123456700003', 'INV/2026/00142', '+20 100 555 0199', 'SA8520000002582140899940', '١٢٣٤٥'):
                self.assertEqual(self.service.translate_text(val), val)
        mock_call.assert_not_called()

    # 4 & 5. Cache miss -> populate -> cache hit (zero second provider call)
    def test_04_05_cache_miss_and_hit(self):
        src = 'تصميم وتطوير الهوية البصرية للشركة'
        with self._mock_google({src: 'Corporate Visual Identity Design'}) as mock_call:
            out1 = self.service.translate_text(src)
            out2 = self.service.translate_text(src)
        self.assertEqual(out1, 'Corporate Visual Identity Design')
        self.assertEqual(out2, 'Corporate Visual Identity Design')
        self.assertEqual(mock_call.call_count, 1)

        cached = self.Cache.search([('normalized_source', '=', src), ('translation_mode', '=', 'translate')])
        self.assertEqual(len(cached), 1)
        self.assertEqual(cached.translated_text, 'Corporate Visual Identity Design')
        self.assertFalse(cached.is_manual)

    # 6. Manual pinned corrections never overwritten
    def test_06_manual_pinned_override(self):
        src = 'إدارة الحملات الإعلانية المدفوعة'
        rec = self.Cache.create({
            'source_text': src,
            'translated_text': 'Paid Media Campaign Management',
            'translation_mode': 'translate',
            'is_manual': True,
        })
        self.assertTrue(rec.is_manual)

        with self._mock_google({src: 'Auto Wrong Translation'}) as mock_call:
            out = self.service.translate_text(src)
        self.assertEqual(out, 'Paid Media Campaign Management')
        mock_call.assert_not_called()

        # Clear automatic cache must preserve pinned manual override
        self.Cache.action_clear_auto_cache()
        self.assertTrue(rec.exists())

    # 7. Local glossary matches take precedence without calling provider
    def test_07_glossary_match(self):
        src = 'مؤسسة الاختبار للتوريدات'
        self.Glossary.create({
            'source_text': src,
            'target_text': 'Test Supplies Establishment',
            'category': 'company',
            'translation_mode': 'translate',
        })
        with self._mock_google() as mock_call:
            out = self.service.translate_text(src)
        self.assertEqual(out, 'Test Supplies Establishment')
        mock_call.assert_not_called()

    # 8. Numeric and protected-token preservation & corruption rejection
    def test_08_numeric_preservation_and_rejection(self):
        src = 'خصم 15% على الفاتورة رقم INV/2026/00142 بقيمة 12,500.50 ريال'
        masked, tokens = self.service._protect_tokens(src)
        self.assertIn('15%', tokens)
        self.assertIn('INV/2026/00142', tokens)
        self.assertIn('12,500.50', tokens)

        # Valid translation preserving all placeholders
        valid_out = f'Discount HROOFTOK0X on invoice HROOFTOK1X valued at HROOFTOK2X SAR'
        with self._mock_google({masked: valid_out}):
            res = self.service.translate_text(src)
        self.assertEqual(res, 'Discount 15% on invoice INV/2026/00142 valued at 12,500.50 SAR')

        # Corrupted translation dropping a placeholder -> MUST be rejected and return original!
        src2 = 'تحويل بقيمة 9,750.25 ريال إلى SA8520000002582140899940'
        masked2, _ = self.service._protect_tokens(src2)
        with self._mock_google({masked2: 'Transfer valued at 750.25 SAR to HROOFTOK0X'}):
            res2 = self.service.translate_text(src2)
        self.assertEqual(res2, src2)

    # 9. Failed translation fallback + googletrans fallback + circuit breaker
    def test_09_failed_translation_fallback(self):
        memo = {}
        svc = self.service.with_context(hroof_tr_memo=memo)
        # 9a. MyMemory fails -> googletrans fallback succeeds
        with self._mock_google(side_effect=RuntimeError('MyMemory quota exceeded')), \
             patch.object(type(self.service), '_call_googletrans', return_value='Google Fallback Description') as mock_g:
            out_g = svc.translate_text('وصف منتج عبر جوجل احتياطي')
        self.assertEqual(out_g, 'Google Fallback Description')
        self.assertEqual(mock_g.call_count, 1)

        # 9b. Both providers unreachable -> circuit breaker opens and original Arabic is returned
        memo2 = {}
        svc2 = self.service.with_context(hroof_tr_memo=memo2)
        with self._mock_google(side_effect=ConnectionError('MyMemory unreachable')) as mock_mm, \
             patch.object(type(self.service), '_call_googletrans', side_effect=ConnectionError('googletrans unreachable')) as mock_g2:
            out1 = svc2.translate_text('وصف منتج غير مخزن مسبقاً 1')
            out2 = svc2.translate_text('وصف منتج غير مخزن مسبقاً 2')
        self.assertEqual(out1, 'وصف منتج غير مخزن مسبقاً 1')
        self.assertEqual(out2, 'وصف منتج غير مخزن مسبقاً 2')
        # Circuit breaker opened after first failure -> only 1 external attempt each
        self.assertEqual(mock_mm.call_count, 1)
        self.assertEqual(mock_g2.call_count, 1)

    # 10. Duplicate request prevention (per-render memo + cache unique key)
    def test_10_duplicate_request_prevention(self):
        memo = {}
        svc = self.service.with_context(hroof_tr_memo=memo)
        src = 'خدمة تصوير فوتوغرافي للمنتجات'
        with self._mock_google({src: 'Product Photography Service'}) as mock_call:
            for _ in range(10):
                self.assertEqual(svc.translate_text(src), 'Product Photography Service')
        self.assertEqual(mock_call.call_count, 1)

    # 11. Person-name transliteration mode (never calls Google semantic translation)
    def test_11_person_name_transliteration(self):
        with self._mock_google() as mock_call:
            self.assertEqual(self.service.translate_text('محمد محسن', mode='transliterate'), 'Mohamed Mohsen')
            self.assertEqual(self.service.translate_text('سعيد السعيد', mode='transliterate'), 'Saeed El-Saeed')
            self.assertEqual(self.service.translate_text('عادل النجار', mode='transliterate'), 'Adel El-Naggar')
            self.assertEqual(self.service.translate_contact('أحمد علي · 0501234567'), 'Ahmed Ali · 0501234567')
        mock_call.assert_not_called()

    # 12, 13, 14, 15. All 8 reports in Arabic (zero calls), English (translated), multi-record, zero record mutation
    def test_12_to_15_all_eight_reports_ar_en_and_no_mutation(self):
        ar_company_partner = self.env['res.partner'].create({
            'name': 'شركة النور للتوريدات',
            'is_company': True,
            'street': 'شارع التحرير',
            'city': 'القاهرة',
            'vat': '310999999900003',
        })
        ar_person_partner = self.env['res.partner'].create({
            'name': 'محمد محسن',
            'is_company': False,
            'city': 'الجيزة',
            'vat': '310888888800003',
        })

        # Create 2 invoices (for multi-record test + Tax Invoice + Delivery Note)
        def _make_move(partner, move_type='out_invoice', reversed_entry=None):
            vals = {
                'move_type': move_type,
                'partner_id': partner.id,
                'company_id': self.company.id,
                'journal_id': self.sale_journal.id,
                'invoice_date': date(2026, 12, 1),
                'date': date(2026, 12, 1),
                'einv_sa_delivery_date': date(2026, 12, 1),
                'hroof_delivery_location': 'مستودع مدينة نصر',
                'hroof_delivery_contact': 'أحمد علي · 0501234567',
                'hroof_delivery_method': 'سيارة الشركة',
                'hroof_delivery_damage_notes': 'لا توجد تلفيات',
                'hroof_cn_reason': 'إلغاء بند التصوير الخارجي',
                'invoice_line_ids': [Command.create({
                    'name': 'إنتاج فيديو إعلاني',
                    'account_id': self.income_account.id,
                    'quantity': 1.0,
                    'price_unit': 5000.0,
                    'tax_ids': [Command.set(self.vat_15.ids)],
                })],
            }
            if reversed_entry:
                vals['reversed_entry_id'] = reversed_entry.id
            if move_type == 'out_refund' and 'l10n_sa_reason' in self.env['account.move']._fields:
                vals['l10n_sa_reason'] = 'BR-KSA-17-reason-1'
            move = self.env['account.move'].with_company(self.company).create(vals)
            move.action_post()
            return move

        inv1 = _make_move(ar_company_partner, 'out_invoice')
        inv2 = _make_move(ar_person_partner, 'out_invoice')
        cn = _make_move(ar_company_partner, 'out_refund', reversed_entry=inv1)

        po = self.env['purchase.order'].with_company(self.company).create({
            'partner_id': ar_company_partner.id,
            'payment_term_id': self.payment_term.id,
            'receipt_acceptance_notes': 'تم الاستلام بنجاح',
            'order_line': [Command.create({
                'product_id': self.product.id,
                'name': 'تجهيز معرض سنوي',
                'product_qty': 1.0,
                'price_unit': 2000.0,
                'receipt_line_notes': 'مكتمل بالكامل',
            })],
        })

        so = self.env['sale.order'].with_company(self.company).create({
            'partner_id': ar_person_partner.id,
            'payment_term_id': self.payment_term.id,
            'order_line': [Command.create({
                'product_id': self.product.id,
                'name': 'إدارة حسابات التواصل الاجتماعي',
                'product_uom_qty': 1.0,
                'price_unit': 3000.0,
            })],
        })

        stmt_wiz = self.env['hroof.statement.wizard'].with_company(self.company).create({
            'partner_id': ar_company_partner.id,
            'company_id': self.company.id,
            'date_from': date(2026, 1, 1),
            'date_to': date(2026, 12, 31),
        })
        stmt_wiz._prepare_statement()

        bc_wiz = self.env['hroof.balance.confirmation.wizard'].with_company(self.company).create({
            'partner_id': ar_company_partner.id,
            'company_id': self.company.id,
            'date': date(2026, 12, 20),
            'balance_date': date(2026, 12, 15),
            'partner_attn': 'قسم المالية',
            'audit_firm_name': 'مكتب المحاسبون المتحدون',
            'audit_partner_name': 'عادل النجار',
            'audit_address': 'شارع التحرير، القاهرة',
            'signatory_name': 'طارق الشريف',
        })
        bc_wiz._prepare_confirmation()

        report_specs = [
            ('hroof_module_customization.action_hroof_tax_invoice', (inv1 + inv2).ids),
            ('hroof_module_customization.action_hroof_credit_note', cn.ids),
            ('hroof_module_customization.action_hroof_delivery_note', inv1.ids),
            ('hroof_module_customization.action_hroof_po', po.ids),
            ('hroof_module_customization.action_hroof_quotation', so.ids),
            ('hroof_module_customization.action_hroof_work_receipt', po.ids),
            ('hroof_module_customization.action_hroof_statement', stmt_wiz.ids),
            ('hroof_module_customization.action_hroof_balance_confirmation', bc_wiz.ids),
        ]

        # 12. Arabic reports render cleanly and NEVER send pure-Arabic values for translation
        with self._mock_google() as mock_ar:
            for xmlid, ids in report_specs:
                html_ar, _ = self.Report.with_context(lang='ar_001')._render_qweb_html(xmlid, ids)
                self.assertTrue(html_ar, f'Empty AR HTML for {xmlid}')
            # Confirm no pure-Arabic string was ever passed to the external provider on AR render
            for call in mock_ar.call_args_list:
                sent_text = call.args[1] if len(call.args) > 1 else call.kwargs.get('text', '')
                self.assertTrue(
                    self.service.contains_latin(sent_text),
                    f'Non-Latin text unexpectedly sent during AR render: {sent_text!r}',
                )

        # 13, 14, 15. English reports translate dynamic Arabic values across all 8 templates
        translations = {
            'شركة النور للتوريدات': 'Al-Nour Supplies Co.',
            'شارع التحرير، القاهرة': 'Tahrir Street, Cairo',
            'شارع التحرير, القاهرة': 'Tahrir Street, Cairo',
            'إنتاج فيديو إعلاني': 'Promotional Video Production',
            'إلغاء بند التصوير الخارجي': 'External Shoot Cancelled',
            'مستودع مدينة نصر': 'Nasr City Warehouse',
            'سيارة الشركة': 'Company Vehicle',
            'لا توجد تلفيات': 'No Damages',
            'تجهيز معرض سنوي': 'Annual Exhibition Setup',
            'مكتمل بالكامل': 'Fully Completed',
            'تم الاستلام بنجاح': 'Received Successfully',
            'إدارة حسابات التواصل الاجتماعي': 'Social Media Management',
            'الدفع خلال HROOFTOK0X يوماً من تاريخ الفاتورة': 'Payment within HROOFTOK0X days of invoice date',
            'قسم المالية': 'Finance Department',
            'مكتب المحاسبون المتحدون': 'United Accountants Firm',
        }
        with self._mock_google(translations):
            # Tax Invoice (multi-record: 1 company + 1 person)
            html_inv, _ = self.Report.with_context(lang='en_US')._render_qweb_html(
                'hroof_module_customization.action_hroof_tax_invoice', (inv1 + inv2).ids)
            text_inv = html_inv.decode('utf-8')
            self.assertIn('Al-Nour Supplies Co.', text_inv)
            self.assertIn('Mohamed Mohsen', text_inv)
            self.assertIn('Promotional Video Production', text_inv)

            # Credit Note (dynamic fields translated, intentional bilingual labels preserved)
            html_cn, _ = self.Report.with_context(lang='en_US')._render_qweb_html(
                'hroof_module_customization.action_hroof_credit_note', cn.ids)
            text_cn = html_cn.decode('utf-8')
            self.assertIn('External Shoot Cancelled', text_cn)
            self.assertIn('إشعار دائن', text_cn)  # intentional bilingual subtitle preserved

            # Delivery Note (mixed contact transliterated + phone preserved)
            html_dn, _ = self.Report.with_context(lang='en_US')._render_qweb_html(
                'hroof_module_customization.action_hroof_delivery_note', inv1.ids)
            text_dn = html_dn.decode('utf-8')
            self.assertIn('Ahmed Ali · 0501234567', text_dn)
            self.assertIn('Nasr City Warehouse', text_dn)

            # PO, Quotation, Works Receipt, Statement, Balance Confirmation
            for xmlid, ids in report_specs[3:]:
                html_en, _ = self.Report.with_context(lang='en_US')._render_qweb_html(xmlid, ids)
                self.assertTrue(html_en, f'Empty EN HTML for {xmlid}')

            html_bc, _ = self.Report.with_context(lang='en_US')._render_qweb_html(
                'hroof_module_customization.action_hroof_balance_confirmation', bc_wiz.ids)
            text_bc = html_bc.decode('utf-8')
            self.assertIn('Adel El-Naggar', text_bc)
            self.assertIn('Tarek El-Sherif', text_bc)
            self.assertIn('Finance Department', text_bc)

        # Verify source records were NEVER modified
        self.assertEqual(ar_company_partner.name, 'شركة النور للتوريدات')
        self.assertEqual(ar_person_partner.name, 'محمد محسن')
        self.assertEqual(inv1.invoice_line_ids[0].name, 'إنتاج فيديو إعلاني')
        self.assertEqual(cn.hroof_cn_reason, 'إلغاء بند التصوير الخارجي')

    # 16. Bidirectional English -> Arabic translation for Arabic reports
    def test_16_english_to_arabic_direction(self):
        # Latin detection & Arabic-only / acronym / numeric bypass
        self.assertTrue(self.service.is_eligible_for_translation('Video Production Service', source_lang='en'))
        self.assertFalse(self.service.is_eligible_for_translation('إنتاج فيديو إعلاني', source_lang='en'))
        self.assertFalse(self.service.is_eligible_for_translation('INV/2026/00142', source_lang='en'))
        self.assertFalse(self.service.is_eligible_for_translation('SAR', source_lang='en'))
        self.assertFalse(self.service.is_eligible_for_translation('310123456700003', source_lang='en'))

        # EN -> AR person-name transliteration (local, zero external calls)
        with self._mock_google() as mock_tr:
            self.assertEqual(
                self.service.translate_text('Mohamed Mohsen', mode='transliterate', source_lang='en', target_lang='ar'),
                'محمد محسن',
            )
            self.assertEqual(
                self.service.translate_contact('Ahmed Ali · 0501234567', source_lang='en', target_lang='ar'),
                'أحمد علي · 0501234567',
            )
        mock_tr.assert_not_called()

        # EN -> AR token protection + cache hit
        src_en = 'Discount 15% on invoice INV/2026/00142 valued at 12,500.50 SAR'
        masked, _ = self.service._protect_tokens(src_en)
        with self._mock_google({masked: 'خصم HROOFTOK0X على الفاتورة HROOFTOK1X بقيمة HROOFTOK2X ريال'}) as mock_en_ar:
            ar1 = self.service.translate_text(src_en, source_lang='en', target_lang='ar')
            ar2 = self.service.translate_text(src_en, source_lang='en', target_lang='ar')
        self.assertEqual(ar1, 'خصم 15% على الفاتورة INV/2026/00142 بقيمة 12,500.50 ريال')
        self.assertEqual(ar2, ar1)
        self.assertEqual(mock_en_ar.call_count, 1)

        # Render an English-data Tax Invoice in Arabic (ar_001) and verify EN fields translate to AR
        en_partner = self.env['res.partner'].create({
            'name': 'Horizon Creative Agency',
            'is_company': True,
            'city': 'Riyadh',
            'vat': '310777777700003',
        })
        en_inv = self.env['account.move'].with_company(self.company).create({
            'move_type': 'out_invoice',
            'partner_id': en_partner.id,
            'company_id': self.company.id,
            'journal_id': self.sale_journal.id,
            'invoice_date': date(2026, 12, 1),
            'date': date(2026, 12, 1),
            'einv_sa_delivery_date': date(2026, 12, 1),
            'invoice_line_ids': [Command.create({
                'name': 'Social Media Campaign Management',
                'account_id': self.income_account.id,
                'quantity': 1.0,
                'price_unit': 4000.0,
                'tax_ids': [Command.set(self.vat_15.ids)],
            })],
        })
        en_inv.action_post()

        with self._mock_google({
            'Horizon Creative Agency': 'وكالة الأفق الإبداعية',
            'Social Media Campaign Management': 'إدارة حملات التواصل الاجتماعي',
        }):
            html_ar, _ = self.Report.with_context(lang='ar_001')._render_qweb_html(
                'hroof_module_customization.action_hroof_tax_invoice', en_inv.ids,
            )
        text_ar = html_ar.decode('utf-8')
        self.assertIn('وكالة الأفق الإبداعية', text_ar)
        self.assertIn('إدارة حملات التواصل الاجتماعي', text_ar)
        # Source English records remain completely unchanged
        self.assertEqual(en_partner.name, 'Horizon Creative Agency')
        self.assertEqual(en_inv.invoice_line_ids[0].name, 'Social Media Campaign Management')

    # 17. Priority 1: Native translate=True fields (partner name, partner address, product, project)
    def test_17_native_translate_fields_priority(self):
        partner = self.env['res.partner'].create({
            'name': 'شركة الأفق',
            'is_company': True,
            'city': 'الرياض',
        })
        partner.with_context(lang='en_US').write({
            'hroof_translated_name': 'Al-Ofoq Official Ltd.',
            'hroof_translated_address': 'Olaya Street, Riyadh 12211, Saudi Arabia',
        })
        partner.with_context(lang='ar_001').write({
            'hroof_translated_name': 'شركة الأفق الرسمية المحدودة',
            'hroof_translated_address': 'شارع العليا، الرياض 12211، المملكة العربية السعودية',
        })

        prod = self.env['product.product'].create({
            'name': 'Annual Branding Retainer',
            'type': 'service',
            'list_price': 10000.0,
        })
        prod.product_tmpl_id.with_context(lang='ar_001').write({
            'name': 'عقد إدارة الهوية التجارية السنوي',
        })

        inv = self.env['account.move'].with_company(self.company).create({
            'move_type': 'out_invoice',
            'partner_id': partner.id,
            'company_id': self.company.id,
            'journal_id': self.sale_journal.id,
            'invoice_date': date(2026, 12, 1),
            'date': date(2026, 12, 1),
            'einv_sa_delivery_date': date(2026, 12, 1),
            'invoice_line_ids': [Command.create({
                'product_id': prod.id,
                'name': 'Annual Branding Retainer',
                'account_id': self.income_account.id,
                'quantity': 1.0,
                'price_unit': 10000.0,
                'tax_ids': [Command.set(self.vat_15.ids)],
            })],
        })

        # Native translate=True fields MUST take priority with ZERO external API calls
        with self._mock_google() as mock_api:
            # English print -> uses native EN partner name, EN partner address, EN product name
            inv_en = inv.with_context(lang='en_US')
            self.assertEqual(inv_en.hroof_tr_partner_name(partner), 'Al-Ofoq Official Ltd.')
            self.assertEqual(partner.with_context(lang='en_US').get_hroof_address(), 'Olaya Street, Riyadh 12211, Saudi Arabia')
            self.assertEqual(inv_en.hroof_tr_line_name(inv.invoice_line_ids[0]), 'Annual Branding Retainer')

            # Arabic print -> uses native AR partner name, AR partner address, AR product name
            inv_ar = inv.with_context(lang='ar_001')
            self.assertEqual(inv_ar.hroof_tr_partner_name(partner), 'شركة الأفق الرسمية المحدودة')
            self.assertEqual(partner.with_context(lang='ar_001').get_hroof_address(), 'شارع العليا، الرياض 12211، المملكة العربية السعودية')
            self.assertEqual(inv_ar.hroof_tr_line_name(inv.invoice_line_ids[0]), 'عقد إدارة الهوية التجارية السنوي')

            # Product renamed/translated AFTER invoice creation (old line.name differs) -> still uses Fanta / اخبار 24
            prod.product_tmpl_id.with_context(lang='en_US').write({'name': 'Fanta'})
            prod.product_tmpl_id.with_context(lang='ar_001').write({'name': 'اخبار 24'})
            self.assertEqual(inv_en.hroof_tr_line_name(inv.invoice_line_ids[0]), 'Fanta')
            self.assertEqual(inv_ar.hroof_tr_line_name(inv.invoice_line_ids[0]), 'اخبار 24')
        mock_api.assert_not_called()

    # 18. Typed translations are immutable: no read-time writes, no language bleed,
    # no automatic overwrite of manual cache rows, verbatim native values.
    def test_18_typed_translations_are_immutable(self):
        partner = self.env['res.partner'].create({
            'name': 'شركة ثابتة',
            'is_company': True,
        })

        # Opening/reading the translation dialog MUST NOT write to the database.
        before = self.service.get_record_translations(partner, 'hroof_translated_name')
        partner.get_field_translations('hroof_translated_name')
        after = self.service.get_record_translations(partner, 'hroof_translated_name')
        self.assertEqual(before, after)
        self.assertFalse((after or {}).get('en_US'))

        # Saving a translation for Arabic only must not copy it into en_US.
        partner.with_context(lang='ar_001').update_field_translations(
            'hroof_translated_name', {'ar_001': 'اسم ثابت'},
        )
        stored = self.service.get_record_translations(partner, 'hroof_translated_name')
        self.assertEqual(stored.get('ar_001'), 'اسم ثابت')
        self.assertEqual((stored.get('en_US') or ''), '')

        # Typed Arabic-row value is returned verbatim (even if Latin-only brand).
        partner.with_context(lang='ar_001').update_field_translations(
            'hroof_translated_name', {'ar_001': 'Fanta'},
        )
        move_ar = self.env['account.move'].with_context(lang='ar_001')
        self.assertEqual(move_ar.hroof_tr_partner_name(partner), 'Fanta')
        stored = self.service.get_record_translations(partner, 'hroof_translated_name')
        self.assertEqual((stored.get('en_US') or ''), '')

        # English report does not mistake the Arabic-only typed row for English;
        # it falls back to cache/API translation of the partner's real name.
        move_en = self.env['account.move'].with_context(lang='en_US')
        with self._mock_google({'شركة ثابتة': 'Fixed Company'}) as mock_api:
            self.assertEqual(move_en.hroof_tr_partner_name(partner), 'Fixed Company')
        mock_api.assert_called_once()

        # Typed/native product translation for ar_001 is authoritative verbatim
        # (no API call) even when the value has no Arabic letters.
        prod = self.env['product.product'].create({
            'name': 'Immutable Product',
            'type': 'service',
        })
        prod.product_tmpl_id.with_context(lang='ar_001').write({'name': 'Fanta'})
        line = self.env['account.move.line'].new({
            'name': 'Immutable Product',
            'product_id': prod.id,
        })
        with self._mock_google() as mock_api:
            self.assertEqual(move_ar.hroof_tr_line_name(line), 'Fanta')
        mock_api.assert_not_called()

        # Explicit typed address override is used verbatim too.
        partner.with_context(lang='ar_001').update_field_translations(
            'hroof_translated_address', {'ar_001': 'Riyadh HQ'},
        )
        self.assertEqual(
            partner.with_context(lang='ar_001').get_hroof_address(), 'Riyadh HQ',
        )

        # First automatic cache translation is never overwritten by later writes.
        src = 'نص مخزن تلقائيا ثابت للاختبار'
        with self._mock_google({src: 'First Automatic Translation'}):
            self.assertEqual(self.service.translate_text(src), 'First Automatic Translation')
        self.service._store_cache(
            src, 'Overwriting Attempt', 'ar', 'en', 'translate', 'mymemory',
        )
        self.assertEqual(self.service.translate_text(src), 'First Automatic Translation')

        # Editing an automatic row in the UI pins it as manual and protects it.
        auto = self.Cache.with_context(hroof_auto_cache=True).create({
            'source_text': 'نص تلقائي قابل للتثبيت',
            'translated_text': 'Old Automatic',
            'translation_mode': 'translate',
            'is_manual': False,
        })
        user_ctx_auto = self.env['hroof.translation.cache'].browse(auto.id)
        user_ctx_auto.write({'translated_text': 'Typed Manual Value'})
        self.assertTrue(user_ctx_auto.is_manual)
        self.assertEqual(user_ctx_auto.provider, 'manual')
        user_ctx_auto.with_context(hroof_auto_cache=True).write(
            {'translated_text': 'Attempted Auto Change'},
        )
        self.assertEqual(user_ctx_auto.translated_text, 'Typed Manual Value')
