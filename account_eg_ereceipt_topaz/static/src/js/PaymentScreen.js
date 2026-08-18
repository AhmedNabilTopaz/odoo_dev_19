odoo.define('account_eg_ereceipt.PaymentScreen', function(require) {
    'use strict';

    const PaymentScreen = require('point_of_sale.PaymentScreen');
    const Registries = require('point_of_sale.Registries');
    const session = require('web.session');

    const EreceiptPosPaymentScreen = PaymentScreen =>
        class extends PaymentScreen {
            async _postPushOrderResolve(order, order_server_ids) {
                try {
                    if (this.env.pos.config.posserial) {
                        const result = await this.rpc({
                            model: 'pos.order',
                            method: 'generate_qr_code',
                            args: [order_server_ids],
                            context: session.user_context,
                        });
                        order.set_ereceipt_qr_code(result || false);
                    }
                } finally {
                    return super._postPushOrderResolve(...arguments);
                }
            }
        };

    Registries.Component.extend(PaymentScreen, EreceiptPosPaymentScreen);

    return PaymentScreen;
});
