# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'odoo_Idvon',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Custom fields for Quotations',
    'author': 'Idvon',
    'depends': ['sale', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
        'report/sale_order_report.xml',
        'data/master_data.xml',
    ],
    'installable': True,
    'application': False,
}
