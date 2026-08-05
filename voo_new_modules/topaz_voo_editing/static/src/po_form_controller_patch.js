/** @odoo-module */
import { FormController } from "@web/views/form/form_controller";
import { patch } from "@web/core/utils/patch";
// We need to import Odoo's lifecycle hooks to attach our bodyguard
import { onMounted, onWillUnmount } from "@odoo/owl";

console.log("SUCCESS: The PO AutoSave JS file has successfully loaded!");

patch(FormController.prototype, {

    setup() {
        super.setup(...arguments);

        // 1. Create the bodyguard function
        this.blockAutosave = (ev) => {
            // Check if we are on a PO and if there are unsaved changes
            if (this.props.resModel === 'purchase.order' && this.model?.root?.isDirty) {
                console.log("Browser lost focus, but we stopped Odoo from auto-saving!");

                // This is the magic command. It kills the 'blur' event immediately,
                // so Odoo's background autosave script never receives it.
                ev.stopImmediatePropagation();
            }
        };

        // 2. Attach the bodyguard when the Purchase Order screen opens
        onMounted(() => {
            // capture: true forces our code to run BEFORE Odoo's code
            window.addEventListener("blur", this.blockAutosave, { capture: true });
            window.addEventListener("pagehide", this.blockAutosave, { capture: true });
            document.addEventListener("visibilitychange", this.blockAutosave, { capture: true });
        });

        // 3. Remove the bodyguard when we leave the screen so we don't break other apps
        onWillUnmount(() => {
            window.removeEventListener("blur", this.blockAutosave, { capture: true });
            window.removeEventListener("pagehide", this.blockAutosave, { capture: true });
            document.removeEventListener("visibilitychange", this.blockAutosave, { capture: true });
        });
    },

//    async beforeLeave() {
//        // This handles when the user clicks a breadcrumb or menu item inside Odoo
//        if (this.props.resModel === 'purchase.order' && this.model?.root?.isDirty) {
//
////            const confirmDiscard = window.confirm(
////                "You have unsaved changes in this Purchase Order (or its lines).\n\n" +
////                "Click 'OK' to DISCARD your changes and leave.\n" +
////                "Click 'Cancel' to stay on this page so you can save manually."
//            );
//
//
//            if (confirmDiscard) {
//                await this.model.root.discard();
//            } else {
//                throw new Error("Navigation stopped by the user to save changes.");
//            }
//
//        } else {
//            return super.beforeLeave(...arguments);
//        }
//    }
    async beforeLeave() {
        // This handles when the user navigates inside Odoo (clicking breadcrumbs or menus)
        if (this.props.resModel === 'purchase.order' && this.model?.root?.isDirty) {

            // Silently wipe the unsaved changes back to the database state
            // and let the user leave without showing any pop-up message.
            await this.model.root.discard();

        } else {
            // For all other apps, run Odoo's normal behavior
            return super.beforeLeave(...arguments);
        }
    }
});