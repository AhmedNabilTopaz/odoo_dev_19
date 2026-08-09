# -*- coding: utf-8 -*-
import json
import logging
from odoo import models

_logger = logging.getLogger(__name__)


class GeneralLedgerBOLHandler(models.AbstractModel):
    _name = 'account.general.ledger.bol.handler'
    _inherit = 'account.general.ledger.report.handler'
    _description = 'General Ledger BOL Custom Handler'

    def _custom_options_initializer(self, report, options, previous_options=None):
        super()._custom_options_initializer(report, options, previous_options=previous_options)

        prev = (previous_options or {})
        options['bol_search'] = prev.get('bol_search', '') or ''
        options['filter_bol_search'] = True

        bol_search = options.get('bol_search')
        if bol_search:
            options['forced_domain'] = options.get('forced_domain', [])
            options['forced_domain'].append(('bill_of_lading', '=', bol_search))

        options['custom_display_config'] = options.get('custom_display_config', {})
        options['custom_display_config'].setdefault('components', {})
        options['custom_display_config']['components']['AccountReportFilters'] = 'bol_tracking.BolSearchFilters'
        options['custom_display_config'].setdefault('templates', {})
        options['custom_display_config']['templates']['AccountReportLineName'] = 'account_reports.GeneralLedgerLineName'

    def _custom_line_postprocessor(self, report, options, lines):
        result = super()._custom_line_postprocessor(report, options, lines)

        bol_search = (options.get('bol_search') or '').strip()
        if not bol_search:
            return result

        aml_ids = []
        aml_line_map = {}
        for line in result:
            parsed = report._parse_line_id(line['id'])[-1]
            markup, model, res_id = parsed
            if (
                model is None
                and markup == {'groupby': 'id_with_accumulated_balance'}
                and isinstance(res_id, str)
                and not res_id.startswith('balance_line_')
            ):
                try:
                    aml_id = json.loads(res_id)[1]
                    aml_ids.append(aml_id)
                    aml_line_map[aml_id] = line
                except (json.JSONDecodeError, IndexError, TypeError):
                    pass

        if aml_ids:
            amls = self.env['account.move.line'].browse(aml_ids).read(['bill_of_lading'])
            bol_map = {aml['id']: aml['bill_of_lading'] or '' for aml in amls}

            for aml_id, line in aml_line_map.items():
                bol = bol_map.get(aml_id, '')
                line['columns'].append({
                    'name': bol,
                    'no_format': bol,
                    'class': 'whitespace_print',
                })

        return result
