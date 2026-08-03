# -*- coding: utf-8 -*-
from odoo import models


class CustomAgedPayableReportHandler(models.AbstractModel):
    _name = 'custom.aged.payable.report.handler'
    _inherit = ['account.aged.payable.report.handler']
    _description = 'Custom Aged Payable Report Handler'

    def _aged_partner_report_custom_engine_common(self, options, internal_type, current_groupby, next_groupby, offset=0, limit=None):
        result = super()._aged_partner_report_custom_engine_common(
            options, internal_type, current_groupby, next_groupby,
            offset=offset, limit=limit,
        )
        return self._add_payment_terms_to_result(result, current_groupby)

    def _prepare_partner_values(self):
        values = super()._prepare_partner_values()
        values['payment_term'] = ''
        return values

    def _common_custom_unfold_all_batch_data_generator(self, internal_type, report, options, lines_to_expand_by_function):
        result = super()._common_custom_unfold_all_batch_data_generator(
            internal_type, report, options, lines_to_expand_by_function,
        )

        for section_key, column_group_dicts in result.items():
            if not section_key.endswith('=>partner_id'):
                continue
            report_line_id = int(section_key[1:section_key.index(']')])
            for column_group_key, expression_totals in column_group_dicts.items():
                payment_term_expression = next(
                    (expression for expression in expression_totals
                     if expression.subformula == 'payment_term'),
                    None,
                )
                if payment_term_expression is None:
                    continue
                for index, (partner_id, _) in enumerate(expression_totals[payment_term_expression]['value']):
                    per_line_key = f'[{report_line_id}]partner_id:{partner_id}=>id'
                    per_line_totals = result.get(per_line_key, {}).get(column_group_key, {})
                    per_line_expression = next(
                        (expression for expression in per_line_totals
                         if expression.subformula == 'payment_term'),
                        None,
                    )
                    terms = []
                    if per_line_expression is not None:
                        terms = list(dict.fromkeys(
                            term for _, term in per_line_totals[per_line_expression]['value'] if term
                        ))
                    value = terms[0] if len(terms) == 1 else ''
                    expression_totals[payment_term_expression]['value'][index] = (partner_id, value)

        return result

    def _add_payment_terms_to_result(self, result, current_groupby):
        if current_groupby == 'id' and isinstance(result, list):
            aml_ids = [gk for gk, _ in result if isinstance(gk, int)]
            if aml_ids:
                payment_terms = {}
                move_lines = self.env['account.move.line'].browse(aml_ids)
                for aml in move_lines:
                    payment_terms[aml.id] = aml.move_id.invoice_payment_term_id.name or ''
                for grouping_key, result_dict in result:
                    if isinstance(grouping_key, int):
                        result_dict['payment_term'] = payment_terms.get(grouping_key, '')
        elif isinstance(result, list):
            for _, result_dict in result:
                result_dict['payment_term'] = ''
        elif isinstance(result, dict):
            result['payment_term'] = ''
        return result
