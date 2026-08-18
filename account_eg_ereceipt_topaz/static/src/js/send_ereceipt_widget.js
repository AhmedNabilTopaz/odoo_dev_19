odoo.define('account_eg_ereceipt.send_ereceipt_widget', function (require) {
'use strict';

    var core = require('web.core');
    var Widget = require("web.Widget");
    var widgetRegistry = require('web.widget_registry');

    var _t = core._t;

    var SendEreceiptWidget = Widget.extend({
        template: 'SendEreceiptWidget',

        events: {
            "click .btn-primary": "click_send_ereceipt",
        },

        init: function (parent, data, child) {
            this._super.apply(this, arguments);
            var self = this;

        },

        click_send_ereceipt: function(event){
            console.log(this);
        },

    })

widgetRegistry.add('send_ereceipt_widget', SendEreceiptWidget);


})