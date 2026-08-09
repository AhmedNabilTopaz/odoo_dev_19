/** @odoo-module **/

import { Component, useState, xml } from "@odoo/owl";
import { AccountReport } from "@account_reports/components/account_report/account_report";
import { AccountReportFilters } from "@account_reports/components/account_report/filters/filters";

export class BolSearchFilters extends AccountReportFilters {
    setup() {
        super.setup();
        this.bolState = useState({
            inputVisible: false,
        });
    }

    onBolButtonClick() {
        this.bolState.inputVisible = !this.bolState.inputVisible;
    }

    onBolInput(ev) {
        const value = ev.target.value.trim();
        this.controller.updateOption("bol_search", value);
    }

    async onBolKeydown(ev) {
        if (ev.key === "Enter") {
            const value = ev.target.value.trim();
            await this.controller.updateOption("bol_search", value, true);
        }
        if (ev.key === "Escape") {
            ev.target.value = "";
            await this.controller.deleteOption("bol_search", true);
        }
    }

    async onBolClear() {
        await this.controller.deleteOption("bol_search", true);
    }
}

BolSearchFilters.template = "bol_tracking.BolSearchFilters";
AccountReport.registerCustomComponent(BolSearchFilters);
