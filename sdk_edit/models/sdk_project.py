# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SdkProject(models.Model):
    _name = 'sdk.project'
    _description = 'SDK Project'

    name = fields.Char(string='Project Name', required=True)
    location = fields.Char(string='Location')

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Project name already exists!')
    ]