# -*- coding: utf-8 -*-
##########################################################################
#
#   Copyright (c) 2015-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
##########################################################################

import logging
from odoo import api, models

_logger = logging.getLogger(__name__)


class WkSkeleton(models.TransientModel):
    _inherit = "wk.skeleton"

    @api.model
    def set_order_partial_paid(self, paymentData):
        """Make the order Paid in Odoo via requests from XML-RPC
        @param paymentData: A standard dictionary consisting of 'order_id', 'journal_id', 'product_data', 'odoo_invoice_id'
        @param context: A Dictionary with key 'ecommerce' to identify the request from E-Commerce
        @return:  A dictionary of status and status message of transaction"""
        ctx = dict(self.env.context or {})
        status = True
        draftInvoiceIds = []
        invoiceId = False
        statusMessage = "Payment Successfully made for Order."
        try:
            journalId = paymentData.get('journal_id', False)
            prodData = paymentData.get('product_data', {})
            odooId = paymentData.get('odoo_invoice_id')
            saleObj = self.env['sale.order'].browse(
                paymentData.get('order_id'))
            if not saleObj.invoice_ids:
                ecommerceInvoiceId = paymentData.get('ecommerce_invoice_id')
                createInvoice = self.create_order_partial_invoice(
                    paymentData.get('order_id'), prodData, ecommerceInvoiceId)
                if createInvoice['status']:
                    draftInvoiceIds.append(createInvoice['invoice_id'])
            elif saleObj.invoice_ids:
                for invoiceObj in saleObj.invoice_ids:
                    if invoiceObj.id == odooId:
                        if invoiceObj.state == 'posted':
                            invoiceId = invoiceObj.id
                        elif invoiceObj.state == 'draft':
                            draftInvoiceIds.append(invoiceObj.id)
                        break
            if draftInvoiceIds:
                invoiceId = draftInvoiceIds[0]
                invoiceObj = self.env[
                    'account.move'].browse(invoiceId).action_post()
            if invoiceId:

                store_credit_amount = paymentData.get('store_credit_amount', 0.0)
                if store_credit_amount > 0.0:
                    self._register_store_credit_payment(store_credit_amount, invoiceId)
                # Setting Context for Payment Wizard
                register_wizard = self.env['account.payment.register'].with_context(**{
                    'active_model': 'account.move',
                    'active_ids': [invoiceId]
                })
                register_wizard_obj = register_wizard.create({
                    'journal_id': journalId
                })
                register_wizard_obj.action_create_payments()
        except Exception as e:
            statusMessage = "Error in creating Payments for Invoice: %s" % str(
                e)
            _logger.debug('## Exception set_order_partial_paid for sale.order(%s) : %s' % (
                paymentData.get('order_id'), statusMessage))
            status = False
        finally:
            return {
                'status_message': statusMessage,
                'status': status
            }
        
    def _register_store_credit_payment(self, store_credit_amount, invoiceId):
        sc_journal_id = False
        instance_id = self.env.context.get('instance_id')
        if store_credit_amount and instance_id:
            instance = self.env['connector.instance'].browse(instance_id)
            sc_journal_id = instance.store_credit_journal_id.id if instance.store_credit_journal_id else False

        if store_credit_amount and sc_journal_id:
            self.env['account.payment.register'].with_context(**{
                'active_model': 'account.move',
                'active_ids': [invoiceId]
            }).create({
                'journal_id': sc_journal_id,
                'amount': store_credit_amount,
            }).action_create_payments()


    @api.model
    def create_order_partial_invoice(self, orderId, prodData, ecommerceInvoiceId=False):
        """Creates Order Invoice by request from XML-RPC.
        @param order_id: Odoo Order ID
        @param prodData: Dictionary containing product and quantity data
        @param ecommerceInvoiceId: Ecomm invoice ref
        @return: a dictionary containig Odoo Invoice IDs and Status with Status Message
        """
        context = dict(self.env.context or {})
        invoiceId = 0
        invoiceObj = False
        status = True
        statusMessage = "Invoice Successfully Created."
        try:
            saleObj = self.env['sale.order'].browse(orderId)
            for inv in saleObj.invoice_ids:
                if inv.ecomm_invoice and inv.ecomm_invoice == ecommerceInvoiceId:
                    invoiceObj = inv
                    break
            if saleObj.state == 'draft':
                self.with_context(context).confirm_odoo_order(orderId)
            if not invoiceObj:
                context['check_move_validity'] = False
                invoiceObj = saleObj._create_invoices()
                invoiceId = invoiceObj.id

                inv_vals = {}
                if context.get('invoice_date'):
                    inv_vals['invoice_date'] = context.get('invoice_date')
                if ecommerceInvoiceId:
                    inv_vals.update({'ecomm_invoice': ecommerceInvoiceId,'name':ecommerceInvoiceId})
                if inv_vals and invoiceObj:
                    invoiceObj.write(inv_vals)
                
                shipping_price = prodData.pop('shipping_amount')
                discount_price = prodData.pop('discount_amount')
                extra_fee = prodData.pop('extra_fee')
                products = []
                for pid in prodData.keys():
                    products.append(int(pid))
                for invoice_line in invoiceObj.invoice_line_ids:
                    product_id = invoice_line.product_id.id
                    if product_id in products:
                        invoice_line.with_context(check_move_validity=False).write(
                            {'quantity': float(prodData.get(str(product_id)))})
                    elif invoice_line.sale_line_ids.name in discount_price:
                        invoice_line.with_context(check_move_validity=False).write(
                            {'price_unit': -float(discount_price.get(invoice_line.sale_line_ids.name))})
                        discount_price.pop(invoice_line.sale_line_ids.name)
                    elif invoice_line.sale_line_ids.is_delivery and invoice_line.price_unit == shipping_price:
                        pass
                    elif invoice_line.sale_line_ids.is_extra_fee and invoice_line.price_unit == extra_fee:
                        pass
                    else:
                        invoice_line.with_context(
                            check_move_validity=False).unlink()
                if discount_price:
                    for name, discountPrice in discount_price.items():
                        service_product_id = self.env['wk.skeleton'].get_default_virtual_product_id(
                            {'name': 'Discount', 'order_id': orderId}, context.get('instance_id'))
                        product = self.env['product.product'].browse(
                            int(service_product_id))
                        account = product.product_tmpl_id.get_product_accounts(
                            invoiceObj.fiscal_position_id)['income']
                        lineData = {
                            'name': "Discount on " + name,
                                    'product_id': int(service_product_id),
                                    'quantity': 1,
                                    'price_unit': -float(discountPrice),
                                    'move_id': invoiceObj.id
                        }
                        if account:
                            lineData.update(account_id=account.id)
                        self.env['account.move.line'].with_context(
                            context).create(lineData)
                invoiceObj.with_context(
                    context)._recompute_cash_rounding_lines()
            else:
                statusMessage = "Invoice Already Created"
        except Exception as e:
            status = False
            statusMessage = "Error in creating Invoice: %s" % str(e)
            _logger.debug('## Exception create_order_partial_invoice for sale.order(%s) : %s' % (
                orderId, statusMessage))
        finally:
            return {
                'status': status,
                'status_message': statusMessage,
                'invoice_id': invoiceId
            }
