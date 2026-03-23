# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'odoo_Idvon',
    'version': '18.0.2.0.0',
    'category': 'Sales',
    'summary': 'Custom fields for Quotations',
    'author': 'Idvon',
    'depends': ['sale', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
        'report/sale_report_views.xml',
    ],
    'installable': True,
    'application': False,
}
