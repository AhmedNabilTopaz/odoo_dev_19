from odoo import models


class AccountJournalDashboard(models.Model):
    _inherit = 'account.journal'

    def _get_journal_dashboard_bank_running_balance(self):
        result = {}
        for journal in self:
            account = journal.default_account_id
            if not account:
                result[journal.id] = (False, 0.0)
                continue

            self.env.cr.execute("""
                SELECT COALESCE(SUM(aml.balance), 0.0), COUNT(aml.id)
                FROM account_move_line aml
                JOIN account_move am ON am.id = aml.move_id
                WHERE aml.account_id = %s
                AND am.state = 'posted'
            """, [account.id])

            balance, count = self.env.cr.fetchone()
            result[journal.id] = (bool(count), balance)

        return result