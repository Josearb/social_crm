{
    'name': 'Social CRM Extension',
    'version': '18.0.1.0.0',
    'category': 'CRM',
    'summary': 'Add social media accounts to customers',
    'description': """
        This module extends CRM to add social media accounts (Facebook, LinkedIn, Twitter)
        to customers and provides website integration.
    """,
    'author': 'Tu Nombre',
    'website': 'https://github.com/tuusuario',
    'depends': ['crm', 'website'],
    'data': [
        'views/res_partner_views.xml',
        'views/website_customer_templates.xml',
        'security/ir.model.access.csv',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}