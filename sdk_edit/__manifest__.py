{
    'name': 'SDK Customization',
    'version': '1.0',
    'summary': 'Custom PDF report for sales quotations like SDK example',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'reports/report_paperformat.xml',
        'reports/custom_external_layout.xml',
        'reports/pdf_with_watermark_template.xml',
        'views/sdk_project_views.xml',
        'views/sale_order_views.xml',
		'views/product_template_view.xml',
		'views/res_company_view.xml',
		'reports/quotation_report.xml',
],
    # 'assets': {
    #         'web.assets_backend': [
    #             'sdk_edit/static/src/css/report.css',
    #         ],
    #     },
    'installable': True,
    'application': False,
}
