from datetime import datetime

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models, _
from odoo.exceptions import AccessError, ValidationError


class HroofDashboard(models.AbstractModel):
    _name = "hroof.kpi.dashboard"
    _description = "Hroof executive financial overview"

    @api.model
    def overview(self, month=None, company_id=None):
        allowed = self.env.companies
        companies = allowed
        if company_id:
            companies = allowed.filtered(lambda company: company.id == company_id)
            if not companies:
                raise AccessError(_("Company outside the active selection."))
        elif len(allowed.currency_id) > 1:
            companies = self.env.company

        today = fields.Date.context_today(self)
        period = datetime.strptime(month, "%Y-%m").date() if month else today.replace(day=1)
        if period > today:
            raise ValidationError(_("Choose the current month or an earlier month."))

        lines = self.env["account.move.line"]
        domain = [("company_id", "in", companies.ids), ("parent_state", "=", "posted")]
        income = {"income", "income_other"}
        expenses = {"expense", "expense_depreciation", "expense_direct_cost", "expense_other"}
        cash = "asset_cash"
        start = period - relativedelta(months=5)
        opening = lines._read_group(domain + [("date", "<", start), ("account_id.account_type", "=", cash)],
                                    [], ["balance:sum"])[0][0] or 0
        history = []
        balance = opening
        for index in range(6):
            first = start + relativedelta(months=index)
            end = min(today, first + relativedelta(months=1, days=-1))
            totals = dict(lines._read_group(
                domain + [("date", ">=", first), ("date", "<=", end),
                          ("account_type", "in", list(income | expenses | {cash}))],
                ["account_type"], ["balance:sum"]))
            change = totals.get(cash, 0)
            balance += change
            history.append(dict(month=first.strftime("%Y-%m"), cash=balance, change=change,
                                revenue=-sum(totals.get(t, 0) for t in income),
                                expenses=sum(totals.get(t, 0) for t in expenses)))
        # Use completed months for the burn rate so a partial month cannot dilute it.
        completed = history[:-1] if period == today.replace(day=1) and today.day != (period + relativedelta(months=1, days=-1)).day else history
        burn = -sum(row["change"] for row in completed) / len(completed)
        forecast = [dict(month=(period + relativedelta(months=i)).strftime("%Y-%m"),
                         cash=balance - burn * i) for i in range(1, 4)]
        return dict(history=history, forecast=forecast, burn=burn,
                    runway=max(0, balance) / burn if burn > 0 else None,
                    month=period.strftime("%Y-%m"), latest=today.strftime("%Y-%m"),
                    currency=companies.currency_id.name,
                    company=companies.id if len(companies) == 1 else 0,
                    combined=len(allowed.currency_id) == 1,
                    companies=[dict(id=c.id, name=c.display_name) for c in allowed])
