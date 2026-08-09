{
    'name': "Topaz helpdesk Tickets",
    'summary': """Add product lines to ticket which make user can select more than one product on each ticket """,
    'description': """   """,

    'author': "Tarek Ashry",
    'company': "Topaz",
    'website': "https://topazsmart.com",

    'category': 'Services',
    'version': '19.0.1',
    'depends': [
        'base',
        'helpdesk',
        'helpdesk_timesheet',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/helpdesk_ticket_view.xml',
    ],
    'installable': True,
    "application": False,
    "auto_install": False,
    'license': 'LGPL-3',
}
