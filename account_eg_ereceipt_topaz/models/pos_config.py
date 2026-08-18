import logging
from datetime import datetime
import requests
import urllib3
import ssl
from dateutil.relativedelta import relativedelta
from odoo import api, fields, models, _

class CustomHttpAdapter (requests.adapters.HTTPAdapter):
    # "Transport adapter" that allows us to use custom ssl_context.

    def __init__(self, ssl_context=None, **kwargs):
        self.ssl_context = ssl_context
        super().__init__(**kwargs)

    def init_poolmanager(self, connections, maxsize, block=False):
        self.poolmanager = urllib3.poolmanager.PoolManager(
            num_pools=connections, maxsize=maxsize,
            block=block, ssl_context=self.ssl_context)


def get_legacy_session():
    ctx = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    ctx.options |= 0x4  # OP_LEGACY_SERVER_CONNECT
    session = requests.session()
    session.mount('https://', CustomHttpAdapter(ctx))
    return session

LOGGER = logging.getLogger(__name__)


class PosConfig(models.Model):
    _inherit = 'pos.config'

    posserial = fields.Char()
    pososversion = fields.Char()
    posmodelframework = fields.Char()
    presharedkey = fields.Char()

    access_token_expiration = fields.Datetime(readonly=True)
    access_token = fields.Text(readonly=True)

    def get_access_token(self):
        now_datetime = datetime.now()
        if self.access_token and self.access_token_expiration > now_datetime:
            return self.access_token
        else:
            data = {
                'grant_type': 'client_credentials',
                'client_id': self.company_id.client_id,
                'client_secret': self.company_id.client_password
            }
            headers = {
                'posserial': self.posserial or "",
                'pososversion': self.pososversion or "",
                # 'posmodelframework': self.posmodelframework or "",
                # 'presharedkey': self.presharedkey or ""
            }
            # response = requests.post(self.company_id.get_access_token_url(), data=data, headers=headers)
            with (
                get_legacy_session() as s,
                s.post(self.company_id.get_access_token_url(), data=data, headers=headers) as response
            ):
                if response.status_code in [200, 201, 202]:
                    res = response.json()
                    self.access_token = res['access_token']
                    self.access_token_expiration = now_datetime + relativedelta(seconds=res['expires_in'])
                    self.env.cr.commit()
                    return self.access_token
                else:
                    LOGGER.info(vars(response))



