/** @odoo-module **/
import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class Overview extends Component {
    static template = "kpis_dashboard.Overview";
    static props = ["*"];

    setup() {
        this.orm = useService("orm");
        this.state = useState({data: null});
        this.request = 0;
        onWillStart(() => this.load(null, null));
    }

    async load(month, company) {
        const request = ++this.request;
        const data = await this.orm.call("hroof.kpi.dashboard", "overview", [month, company]);
        if (request === this.request) {
            this.state.data = data;
        }
    }

    number(value, digits = 0) {
        return value == null ? "—" : value.toLocaleString("en-US", {maximumFractionDigits: digits});
    }

    get cards() {
        const d = this.state.data;
        const [prev, cur] = d.history.slice(-2);
        const profit = cur.revenue - cur.expenses;
        const pct = (n, base) => base ? this.number(100 * n / base, 1) + "%" : "—";
        const previous = this.monthName(prev.month);
        return [
            ["الإيرادات", "Revenue", this.number(cur.revenue), pct(cur.revenue - prev.revenue, Math.abs(prev.revenue)) + " vs " + previous],
            ["صافي الربح", "Net Profit", this.number(profit), "هامش الربح · Net margin " + pct(profit, cur.revenue)],
            ["الكاش في البنوك", "Cash in Banks", this.number(cur.cash), this.number(cur.change) + " vs " + previous],
            ["المدى النقدي", "Cash Runway", d.runway == null ? "—" : this.number(d.runway, 1) + " شهر", d.burn > 0 ? "متوسط الحرق · Avg burn " + this.number(d.burn) + "/mo" : "لا يوجد حرق نقدي · No net burn"],
        ];
    }

    monthName(month, locale = "en") {
        return new Intl.DateTimeFormat(locale, {month: "short", timeZone: "UTC"}).format(new Date(month + "-01T00:00:00Z"));
    }

    get charts() {
        const d = this.state.data;
        return [
            this.chart("الإيرادات مقابل المصروفات", "Revenue vs Expenses", d.history,
                [["revenue", "الإيرادات · Revenue", "#36a76b"], ["expenses", "المصروفات · Expenses", "#626b65"]]),
            this.chart("رصيد الكاش وتوقعه", "Cash Balance & Forecast",
                [...d.history, ...d.forecast].map((r, i) => ({month: r.month, [i < 6 ? "actual" : "forecast"]: r.cash})),
                [["actual", "فعلي · Actual", "#252525"], ["forecast", "متوقع · Forecast", "#dfa128"]]),
        ];
    }

    chart(ar, en, rows, series) {
        const values = rows.flatMap(r => series.map(([k]) => (r[k] || 0) / 1000));
        const low = Math.min(0, ...values);
        const high = Math.max(0, ...values);
        const range = high - low || 1;
        const y = v => 134 - 120 * (v - low) / range;
        const step = 365 / rows.length;
        const ticks = Array.from({length: 5}, (_, i) => {
            const value = low + range * i / 4;
            return {y: y(value), label: this.number(value, 2)};
        });
        const groups = rows.map((r, i) => {
            const x = 50 + (i + 0.5) * step;
            const active = series.filter(([k]) => r[k] != null);
            const width = 0.7 * step / active.length;
            const bars = active.map(([k, label, color], j) => ({
                x: x - 0.35 * step + width * j, y: Math.min(y(0), y(r[k] / 1000)),
                height: Math.abs(y(0) - y(r[k] / 1000)), width, color,
                title: r.month + " · " + label + " " + this.number(r[k]),
            }));
            return {x, bars, month: r.month, en: this.monthName(r.month), ar: this.monthName(r.month, "ar")};
        });
        return {ar, en, ticks, groups, series};
    }
}
registry.category("actions").add("kpis_dashboard.overview", Overview);
