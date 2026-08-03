/** @odoo-module **/

import BarcodePickingModel from '@stock_barcode/models/barcode_picking_model';
import { patch } from "@web/core/utils/patch";

patch(BarcodePickingModel.prototype, {

    /**
     * Override setData to store vendor and purchase order information
     */
    setData(data) {
        super.setData(...arguments);

        // Store vendor info directly as properties on the model
        this.vendor_name = data.data.vendor_name || false;
        this.purchase_order = data.data.purchase_order || false;
        this.purchase_id = data.data.purchase_id || false;
        this.product_barcode = data.data.product_barcode || false;
    },

});