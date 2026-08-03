# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

from odoo import api, fields, models


class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["sale.order", 'mail.thread']

    comment_id = fields.Char("Comment Id",)

    @api.model
    def post_message(self, data):
        order_id = data.get('order_id')
        comment = data.get('comment')
        commentid = data.get('commentid')
        order_obj = self.browse(order_id)

        if order_obj.comment_id:
            comments_id = order_obj.comment_id.split(',')
            if commentid not in comments_id:
                order_obj.message_post(body=comment)
                order_obj.comment_id = order_obj.comment_id+","+str(commentid)
        else:
            order_obj.message_post(body=comment)
            order_obj.comment_id = str(commentid)
        return True
