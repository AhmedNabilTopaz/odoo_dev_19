# -*- coding: utf-8 -*-
""" init object """
from odoo import fields, models, api, _ ,tools, SUPERUSER_ID
from odoo.exceptions import ValidationError,UserError
from datetime import datetime , date ,timedelta
from odoo.tools import DEFAULT_SERVER_DATETIME_FORMAT as DTF
from odoo.tools import DEFAULT_SERVER_DATE_FORMAT as DF
from dateutil.relativedelta import relativedelta
from odoo.fields import Datetime as fieldsDatetime
import calendar
from odoo import http
from odoo.http import request
from odoo import tools

import logging

LOGGER = logging.getLogger(__name__)


class PosBranch(models.Model):
    _inherit = 'pos.branch'

    street = fields.Char()
    zip = fields.Char(change_default=True)
    city = fields.Char()
    state_id = fields.Many2one("res.country.state", string='State', ondelete='restrict',
                               domain="[('country_id', '=?', country_id)]")
    country_id = fields.Many2one('res.country', string='Country', ondelete='restrict')
    building_number = fields.Char(required=True)
    region_city = fields.Char(required=True)
    floor = fields.Char(string="", default="", required=False, )
    room = fields.Char(string="", default="", required=False, )
    landmark = fields.Char(string="", default="", required=False, )
    additional_information = fields.Char(string="", default="", required=False, )
    activity_code = fields.Char(string="", default="", required=True, help="Default Value of Tax payer activity code in invoices" )
    branch_code = fields.Char()

