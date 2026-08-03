{
    'name': 'Topaz Product Analysis',
    'depends': ['stock','stock_account'],
    'data' : [
        'security/ir.model.access.csv',
        'data/product_availability_cron.xml',
        'views/product_analysis.xml',
        'views/stock_location.xml'
    ]
}
