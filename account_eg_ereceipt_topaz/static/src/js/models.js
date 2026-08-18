odoo.define('account_eg_ereceipt.models', function(require) {
"use strict";

    var models = require('point_of_sale.models');
    var rpc = require('web.rpc');
    var screens = require('point_of_sale.screens');

    models.load_fields("product.product", ['item_type', 'item_code']);


//    var _super_posmodel = models.PosModel.prototype;
//    models.PosModel = models.PosModel.extend({
//
//        _save_to_server: function(orders, options) {
//            var self = this;
//            return _super_posmodel._save_to_server.call(this, orders, options).then(function(new_orders) {
//                if (new_orders != null) {
//                    new_orders.forEach(function(order) {
//                        if (order) {
//                            rpc.query({
//		                        model: 'pos.order',
//		                        method: 'return_new_order',
//		                        args: [order],
//
//		                        }).then(function(output) {
//                                    var order_date = new Date(output.date_order);
//                                    var order_date_local = moment(order_date).add(2, 'hours');
//                                    output.date_order = moment(order_date_local).format('YYYY-MM-DD HH:mm:ss');
//		                            self.db.all_orders_list.unshift(output);
//		                            self.db.get_orders_by_id[output.id] = output;
//		                    });
//                        }
//                    });
//                }
//                return new_orders;
//            });
//        }
//    });

    screens.ReceiptScreenWidget.include({
        show: function () {
            var self = this;
            var _super = this._super;
            if(this.pos.config.posserial){
//                this.pos.get_order()._check_printed = false;
//                for(var i=0 ; i < 1000 ; i++) for(var j = 0; j < 2500; j++) for(var k = 0 ; k < 10000; k++) ;
    //            for(var i=0 ; i < 1000 ; i++) for(var j = 0; j < 1000; j++) ;
                setTimeout(function(){
                    _super.call(self);
                }, 10000);

            }else{
                this._super();
            }

        },
        print_web: function(){
            this.pos.get_order()._check_printed = true;
            this._super();
        },
//        print: function() {
//            this.pos.get_order()._check_printed = true;
//            this._super();
//        },
//        click_next: function() {
//            var order = this.pos.get_order();
//            if(!this.pos.config.posserial || order._check_printed){
//                order.finalize();
//            }
//        },
    });

})