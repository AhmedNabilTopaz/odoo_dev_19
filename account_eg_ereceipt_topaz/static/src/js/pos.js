odoo.define('account_eg_ereceipt.pos', function (require) {
"use strict";

var { PosGlobalState, Order } = require('point_of_sale.models');
const Registries = require('point_of_sale.Registries');

const EreceiptPosGlobalState = (PosGlobalState) => class EreceiptPosGlobalState extends PosGlobalState {
    is_ereciept_configured() {
        return this.env.pos.config.posserial;
    }
}
Registries.Model.extend(PosGlobalState, EreceiptPosGlobalState);

const EreceiptPosOrder = (Order) => class EreceiptPosOrder extends Order {

    init_from_JSON(json) {
        super.init_from_JSON(...arguments);
        this.ereceipt_qr_code = json.ereceipt_qr_code || "";
    }
    export_as_JSON() {
        const json = super.export_as_JSON(...arguments);
        json.ereceipt_qr_code = this.ereceipt_qr_code || "";
        return json;
    }
    export_for_printing() {
        var result = super.export_for_printing(...arguments);
        result.ereceipt_qr_code = this.get_ereceipt_qr_code();
        return result;
    }
    set_ereceipt_qr_code(ereceipt_qr_code) {
        this.ereceipt_qr_code = ereceipt_qr_code;
    }
    get_ereceipt_qr_code() {
        return this.ereceipt_qr_code;
    }
    wait_for_push_order() {
        var result = super.wait_for_push_order(...arguments);
        result = Boolean(result || this.pos.is_ereciept_configured());
        return result;
    }
}
Registries.Model.extend(Order, EreceiptPosOrder);

});
