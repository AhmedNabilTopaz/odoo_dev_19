{
    'name': 'CRM Integration',
    'version': '1.0',
    'category': 'Sales/CRM',
    'summary': 'Custom API integration for CRM modules',
    'description': """
        This module provides custom integration endpoints and logic
        for managing CRM leads, customers, and opportunities.
    """,
    'author': 'mohamed fathy',
    'website': 'https://www.yourwebsite.com',

    # Dependencies ensure Odoo loads these modules before yours
    'depends': ['base', 'crm', 'contacts','purchase'],

    # Always load these data files
    'data': [
        # 'security/ir.model.access.csv',
        'views/crm_integration_views.xml',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}