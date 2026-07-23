# -*- coding: utf-8 -*-
import math

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import json


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    project_id = fields.Many2one('sdk.project', string='Project')
    page_numbers=fields.Integer('Pages',compute='_calculate_pagenumbers',defualt=3)
    # =====================
    # SUMMARY (PARENT ONLY)
    # =====================
    sdk_summary_data = fields.Text(
        compute='_compute_sdk_summary_data',
        string='SDK Summary Data (JSON)',
        help='Stores TOP parent category totals only'
    )

    # =====================
    # CATEGORY TABLE DATA
    # =====================
    sdk_category_lines_data = fields.Text(
        compute='_compute_sdk_category_lines_data',
        string='SDK Category Lines Data (JSON)',
        help='Parent category tables with child category sections'
    )

    # =====================
    # RELATIONS
    # =====================
    term_line_ids = fields.One2many(
        "sale.order.term.line",
        "sale_order_id",
        string="Terms & Conditions"
    )

    # =====================
    # TOTALS
    # =====================
    term_percentage_total = fields.Float(
        string="Total Percentage",
        compute="_compute_term_totals",
        store=True
    )

    term_total = fields.Monetary(
        string="Terms Total",
        compute="_compute_term_totals",
        currency_field="currency_id",
        store=True
    )
    def _calculate_pagenumbers(self):
        for order in self:
            order.page_numbers = 3
            no_line=len(order.order_line)+len(order.term_line_ids)
            if no_line>8:
                order.page_numbers += math.floor(no_line / 9)

    # =====================
    # COMPUTE TOTALS
    # =====================
    @api.depends("term_line_ids.percentage", "term_line_ids.amount")
    def _compute_term_totals(self):
        for order in self:
            order.term_percentage_total = sum(order.term_line_ids.mapped("percentage"))
            order.term_total = sum(order.term_line_ids.mapped("amount"))

    # =====================
    # VALIDATION
    # =====================
    @api.constrains("term_line_ids", "term_line_ids.percentage")
    def _check_term_percentage_total(self):
        for order in self:
            total = sum(order.term_line_ids.mapped("percentage"))
            if total > 100:
                raise ValidationError(
                    "Total percentage of Terms & Conditions cannot exceed 100%."
                )

    # ======================================================
    # SUMMARY DATA (PARENT CATEGORY TOTALS ONLY)
    # ======================================================
    @api.depends('order_line', 'order_line.product_id', 'order_line.product_id.categ_id',
                 'order_line.price_unit', 'order_line.product_uom_qty', 'order_line.discount')
    def _compute_sdk_summary_data(self):
        for order in self:
            parent_totals = {}
            grand_total = 0.0
            total_discount = 0.0

            for line in order.order_line:
                if not line.product_id or not line.product_id.categ_id:
                    continue

                # Get TOP parent category
                category = line.product_id.categ_id
                while category.parent_id:
                    category = category.parent_id

                # Calculate Discount: (Unit Price * Qty) - Subtotal
                gross_price = line.price_unit * line.product_uom_qty
                line_discount = gross_price - line.price_subtotal
                total_discount += line_discount

                subtotal = line.price_subtotal
                grand_total += subtotal

                parent_totals.setdefault(category.name, 0.0)
                parent_totals[category.name] += subtotal

            order.sdk_summary_data = json.dumps({
                "categories": [
                    {"category_name": name, "total": total}
                    for name, total in sorted(parent_totals.items())
                ],
                "grand_total": grand_total,
                "total_discount": total_discount
            }, ensure_ascii=False)

    # ======================================================
    # CATEGORY TABLE DATA (PARENT → CHILD → LINES)
    # ======================================================
    @api.depends('order_line', 'order_line.product_id', 'order_line.product_id.categ_id',
                 'order_line.price_unit', 'order_line.product_uom_qty', 'order_line.discount')
    def _compute_sdk_category_lines_data(self):
        for order in self:
            parents = {}

            for line in order.order_line:
                product = line.product_id
                if not product or not product.categ_id:
                    continue

                # Identify Top Parent and immediate Child category
                category = product.categ_id
                child_category = category
                while category.parent_id:
                    # Keep the child_category reference one level below the top parent
                    child_category = category
                    category = category.parent_id

                parent_name = category.name
                child_name = child_category.name
                subtotal = line.price_subtotal

                parents.setdefault(parent_name, {
                    "parent_name": parent_name,
                    "total": 0.0,
                    "children": {}
                })

                parents[parent_name]["total"] += subtotal

                parents[parent_name]["children"].setdefault(child_name, {
                    "child_name": child_name,
                    "lines": [],
                    "total": 0.0
                })

                line_data = {
                    "name": line.name,
                    "product_id": product.id,
                    "brand": product.brand or '',
                    "model": product.model or '',
                    "quantity": line.product_uom_qty,
                    "discount": line.discount,
                    "price_unit": line.price_unit,
                    "price_subtotal": subtotal,
                }

                parents[parent_name]["children"][child_name]["lines"].append(line_data)
                parents[parent_name]["children"][child_name]["total"] += subtotal

            # Format into final JSON structure
            result = {"parents": []}
            for parent_key in sorted(parents.keys()):
                parent = parents[parent_key]
                # Convert children dictionary to a sorted list
                sorted_children = sorted(
                    parent["children"].values(),
                    key=lambda x: x["child_name"]
                )
                parent["children"] = sorted_children
                result["parents"].append(parent)

            order.sdk_category_lines_data = json.dumps(result, ensure_ascii=False)

    # =====================
    # ONCHANGE
    # =====================
    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        if self.project_id and self.partner_id:
            if self.partner_id.state_id:
                self.project_id.location = f"{self.partner_id.state_id.name} - {self.partner_id.city or ''}"
            elif self.partner_id.city:
                self.project_id.location = self.partner_id.city
        super()._onchange_partner_id()
