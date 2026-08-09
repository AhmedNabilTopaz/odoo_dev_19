/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { AccountDashboardKanbanCard } from "@account/components/account_dashboard_kanban/account_dashboard_kanban";

patch(AccountDashboardKanbanCard.prototype, {
    get data() {
        const data = super.data;
        return {
            ...data,
            ledger_balance_formatted: data.ledger_balance_formatted || "0.00",
        };
    },
});