import base64
import requests
import logging
from datetime import datetime
from dateutil.relativedelta import relativedelta

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

LOGGER = logging.getLogger(__name__)


class ResCompany(models.Model):
    _inherit = 'res.company'

    # --- ETA Physical Address & Activity Details ---
    building_number = fields.Char(string="Building Number")
    region_city = fields.Char(string="Region/City")
    floor = fields.Char(string="Floor", default="")
    room = fields.Char(string="Room", default="")
    landmark = fields.Char(string="Landmark", default="")
    additional_information = fields.Char(string="Additional Info", default="")
    activity_code = fields.Char(string="Activity Code", help="Tax payer activity code")

    # --- ETA Environment Settings ---
    document_type_version = fields.Selection(
        selection=[('0.9', '0.9'), ('1.0', '1.0'), ('1.2', '1.2')],
        string="Document Version",
        default='1.2'
    )
    is_etax_production = fields.Boolean(string="Is Production Environment?", default=False)

    # --- ETA API Credentials ---
    client_id = fields.Char(string="Client ID")
    client_password = fields.Char(string="Client Secret 1")

    # --- API URLs ---
    testing_token_access_url = fields.Char(default="https://id.preprod.eta.gov.eg/connect/token", required=True)
    testing_api_url = fields.Char(default="https://api.preprod.invoicing.eta.gov.eg", required=True)

    production_token_access_url = fields.Char(default="https://id.eta.gov.eg/connect/token", required=True)
    production_api_url = fields.Char(default="https://api.invoicing.eta.gov.eg", required=True)

    # --- Live Token Management ---
    access_token_expiration = fields.Datetime(readonly=True)
    access_token = fields.Text(readonly=True)

    @api.constrains('is_etax_production', 'document_type_version')
    def _check_doc_type(self):
        for rec in self:
            if rec.is_etax_production and rec.document_type_version not in ('1.0', '1.2'):
                raise ValidationError(_('For the production environment, you must select version 1.0 or 1.2.'))

    def get_access_token_url(self):
        self.ensure_one()
        return self.production_token_access_url if self.is_etax_production else self.testing_token_access_url

    def get_api_url(self):
        self.ensure_one()
        return self.production_api_url if self.is_etax_production else self.testing_api_url

    def get_access_token(self):
        self.ensure_one()
        now_datetime = datetime.now()

        # Return existing valid token if it hasn't expired
        if self.access_token and self.access_token_expiration and self.access_token_expiration > now_datetime:
            return self.access_token

        # Otherwise, request a new token
        if not self.client_id or not self.client_password:
            raise ValidationError(_('Please configure the ETA Client ID and Password on the company profile.'))

        pass_string = f"{self.client_id}:{self.client_password}"
        pass_base64 = base64.b64encode(pass_string.encode('utf-8')).decode('utf-8')

        headers = {
            'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
            'Authorization': f'Basic {pass_base64}'
        }

        try:
            response = requests.post(
                self.get_access_token_url(),
                data={'grant_type': 'client_credentials'},
                headers=headers,
                timeout=10
            )

            if response.status_code in [200, 201, 202]:
                res = response.json()
                self.access_token = res['access_token']
                self.access_token_expiration = now_datetime + relativedelta(seconds=res['expires_in'])
                return self.access_token
            else:
                LOGGER.error(f"ETA Token Error: {response.text}")
                raise ValidationError(_('Failed to fetch ETA access token. Check credentials and connection.'))

        except requests.exceptions.RequestException as e:
            LOGGER.error(f"ETA Connection Error: {str(e)}")
            raise ValidationError(_('Could not connect to the ETA server. Please try again later.'))