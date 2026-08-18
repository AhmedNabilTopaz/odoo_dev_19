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


class PosQrcode(http.Controller):

    @http.route('/pos/qr_code/<string:receipt_ref>', type='http', auth='user')
    def pos_web(self, receipt_ref):
        if receipt_ref:
            pos_order = request.env['pos.order'].search([('pos_reference', '=', receipt_ref)])
            qr_code = pos_order.generate_qr_code()
            headers = {'Content-type': 'image/png'}
            return request.make_response(qr_code, headers)