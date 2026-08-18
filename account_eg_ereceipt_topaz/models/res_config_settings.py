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

# Preparation For the Line
class CustomLocationLine(models.Model):
    _name = 'custom.location.line'
    _description = 'Custom Location Line'
    #Sort location by its Location code
    _order = 'location_code'

    # posserial = fields.Char()
    # pososversion = fields.Char()
    # posmodelframework = fields.Char()
    # presharedkey = fields.Char()

    # access_token_expiration = fields.Datetime(readonly=True)
    # access_token = fields.Text(readonly=True)

    # I Use it because it was a missing attribute in the lines
    company_id = fields.Many2one(
        'res.company',
        required=True,
        readonly=True,
        default=lambda self: self.env.company
    )

    """
        Location & Code & Notes Are Declaring Logic is under them 
    """
    location_id = fields.Many2one(
        'stock.location',
        string="Location",
        domain="[('usage', '=', 'internal'), ('warehouse_id', '=', 1)]",
        required=True,
        store=True
    )

    location_code = fields.Char(
        string="Code",
        required=True,
        store=True
    )
    branch_code = fields.Char(
        string="BranchCode",
        required=True,
        store=True
    )

    notes = fields.Text(string="Notes")

    # Mark a location as a default Location
    is_default = fields.Boolean(
        string="Default Location",
    )
    """
    _unset_other_defaults() > Here I declare others which is others line and in there it checks where is_default=True 
                              and Change it to False and this method i will apply it in ORM Methods
        write > every time we update something in lines it Checks if the update has a new default so it apply it 
        create > every time we create somthing at lines it checks if the new line is a default location and apply it 
    """
    def _unset_other_defaults(self):
        others = self.search([
            ('company_id', '=', self.company_id.id),
            ('id', '!=', self.id),
            ('is_default', '=', True)
        ])
        others.write({'is_default': False})

    def write(self, vals):
        res = super().write(vals)
        for rec in self:
            if vals.get('is_default') and rec.is_default:
                rec._unset_other_defaults()
        return res

    @api.model_create_multi
    def create(self, vals):
        record = super().create(vals)
        if any('is_default' in item for item in vals):
            record._unset_other_defaults()
        return record

# A Transient model Beacause its a Configurations not a business Records so i dont need a permanent Storage
class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    custom_location_line_ids = fields.Many2many(
        'custom.location.line',
        compute='_compute_custom_locations',
        inverse='_inverse_custom_locations',
        string="Location Lines",
        domain="[('company_id', '=', company_id)]"
    )
    module_product_email_template = fields.Boolean("Specific Email")
    posserial = fields.Char()
    pososversion = fields.Char()
    posmodelframework = fields.Char()
    presharedkey = fields.Char()

    access_token_expiration = fields.Datetime(readonly=True)
    access_token = fields.Text(readonly=True)

    # Here it load location line for the selected company
    @api.depends('company_id')
    def _compute_custom_locations(self):
        for record in self:
            company = record.company_id or self.env.company
            record.custom_location_line_ids = self.env['custom.location.line'].search([
                ('company_id', '=', company.id)
            ])

    #Here it Saves Changes made in the User interface back to the database
    def _inverse_custom_locations(self):
        for record in self:
            company = record.company_id or self.env.company
            """
            in the next loop If a user creates a new record without a company 
            now this assigned a company for it although there is only one so the bug is fixed :) 
            """
            for line in record.custom_location_line_ids.filtered(lambda l: not l.company_id):
                line.company_id = company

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

# Automatically determine which WH a stock location belongs to (if it exist)
class StockLocation(models.Model):
    _inherit = 'stock.location'

    warehouse_id = fields.Many2one(
        'stock.warehouse',
        string="Warehouse",
        compute='_compute_warehouse_id',
        #Store because it doesn't search while it is not
        store=True
    )

    # It Searches for HW where lot_stock_id = location.id and assigns the WH to werehouse_id if exist otherwise set False
    @api.depends('warehouse_id.lot_stock_id')
    def _compute_warehouse_id(self):
        for location in self:
            warehouse = self.env['stock.warehouse'].search([
                ('lot_stock_id', '=', location.id)
                #Limit=1 > Gives only the First WH that have that condition
            ], limit=1)
            location.warehouse_id = warehouse.id if warehouse else False
