/** @odoo-module */
import { ListController } from "@web/views/list/list_controller";
import { patch } from "@web/core/utils/patch";
import { onMounted, onWillUnmount } from "@odoo/owl";


patch(ListController.prototype, {
    setup() {
        super.setup(...arguments);

        // 1. The executioner function that wipes the checkboxes
        this.clearAllCheckboxes = () => {
            if (this.model && this.model.root) {
                if (typeof this.model.root.clearSelection === 'function') {
                    this.model.root.clearSelection();
                } else if (this.model.root.records) {
                    this.model.root.records.forEach((record) => {
                        if (record.selected && typeof record.toggleSelection === 'function') {
                            record.toggleSelection(false);
                        }
                    });
                    if (this.model.root.isDomainSelected) {
                        this.model.root.isDomainSelected = false;
                    }
                }
            }
        };

        // 2. The Motion Sensor
        this.actionClickListener = (ev) => {
            // Check if the physical mouse click landed on a dropdown menu item
            const clickedDropdownItem = ev.target.closest('.dropdown-item, .o_menu_item');

            if (clickedDropdownItem) {

                // Wait exactly 0.5 seconds so Odoo has time to read
                // what the user checked before we wipe them out!
                setTimeout(() => {
                    this.clearAllCheckboxes();
                }, 500);
            }
        };

        // 3. Turn the sensor ON when the list view opens
        onMounted(() => {
            window.addEventListener("click", this.actionClickListener, { capture: true });
        });

        // 4. Turn the sensor OFF when we leave the list view
        onWillUnmount(() => {
            window.removeEventListener("click", this.actionClickListener, { capture: true });
        });
    }
});