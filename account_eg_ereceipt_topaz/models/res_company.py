# -*- coding: utf-8 -*-
""" init object """
import base64
import requests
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


class ResCompany(models.Model):
    _inherit = 'res.company'

    # branch_id = fields.Char(required=True, )
    building_number = fields.Char(required=True)
    region_city = fields.Char(required=True)
    floor = fields.Char(string="", default="", required=False, )
    room = fields.Char(string="", default="", required=False, )
    landmark = fields.Char(string="", default="", required=False, )
    additional_information = fields.Char(string="", default="", required=False, )
    activity_code = fields.Char(string="", default="", required=True, help="Default Value of Tax payer activity code in invoices" )
    document_type_version = fields.Selection(selection=[('0.9', '0.9'), ('1.0', '1.0')])
    is_etax_production = fields.Boolean(default=False)

    client_id = fields.Char(required=True)
    client_password = fields.Char(required=True)

    testing_token_access_url = fields.Char(default="https://id.preprod.eta.gov.eg/connect/token", required=True,)
    testing_api_url = fields.Char(string="", default="https://api.preprod.invoicing.eta.gov.eg", required=True, )

    production_token_access_url = fields.Char(default="https://id.eta.gov.eg/connect/token", required=True,)
    production_api_url = fields.Char(string="", default="https://api.invoicing.eta.gov.eg", required=True,)

    access_token_expiration = fields.Datetime(readonly=True)
    access_token = fields.Text(readonly=True)

    pin_code = fields.Char()
    token_url = fields.Char()

    @api.constrains('is_etax_production', 'document_type_version')
    def check_doc_type(self):
        if self.is_etax_production and self.document_type_version != '1.0':
            raise ValidationError(_('For production environment you have to select version 1.0'))

    def get_access_token_url(self):
        if self.is_etax_production:
            return self.production_token_access_url
        else:
            return self.testing_token_access_url

    def get_api_url(self):
        if self.is_etax_production:
            return self.production_api_url
        else:
            return self.testing_api_url

    def get_access_token(self):
        now_datetime = datetime.now()
        if self.access_token and self.access_token_expiration > now_datetime:
            return self.access_token
        else:
            pass_string = "%s:%s" % (self.client_id, self.client_password)
            pass_base64 = base64.b64encode(bytes(pass_string, 'utf-8')).decode('utf-8')
            response = requests.post(self.get_access_token_url(), data={'grant_type': 'client_credentials'},
                                     headers={'client_id': self.client_id, 'client_secret': self.client_password,
                                              'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
                                              'Authorization': ('Basic %s' % pass_base64)})
            if response.status_code in [200, 201, 202]:
                res = response.json()
                self.access_token = res['access_token']
                self.access_token_expiration = now_datetime + relativedelta(seconds=res['expires_in'])
                self.env.cr.commit()
                return self.access_token
            else:
                print(vars(response))
                raise ValidationError(_('No valid access token or access token expired'))


