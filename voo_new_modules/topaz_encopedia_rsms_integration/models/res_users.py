from odoo import models, fields


class ResUsers(models.Model):
    _inherit = 'res.users'

    rsms_branch_mapping_ids = fields.One2many(
        'rsms.branch.mapping',  # اسم الموديل
        'user_id',  # اسم الحقل في rsms.branch.mapping
        string='RSMS Branches',
        help='الفروع المرتبطة بهذا المستخدم'
    )