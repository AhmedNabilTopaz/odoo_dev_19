
{
    'name': 'Encopedia RSMS API',
    'version': '19.0.1.0.0',
    'summary': 'Revenue Share Management System API',
    'description': '''
        REST API for Revenue Share Management System.
        Provides invoice data with revenue sharing calculations.
        Includes token-based authentication and audit logging.
    ''',
    'author': 'Topaz Smart',
    'depends': ['account', 'stock', 'account_accountant', 'base'],
    'data': [
        'security/ir.model.access.csv',
        # 'views/res_config_settings_views.xml',
        'views/api_access_token_views.xml',
        'views/api_access_log_views.xml',
        'views/rsms_mapping_view.xml',
        'views/menu_views.xml',
		'views/res_users.xml',
],
    'installable': True,
    'application': False,
    'auto_install': False,
}
