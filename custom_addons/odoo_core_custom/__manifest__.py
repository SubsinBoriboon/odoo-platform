{
    'name': 'Odoo Core Custom',
    'version': '17.0.1.0.0',
    'category': 'Custom',
    'summary': 'Base custom module for Odoo Community ERP implementation',
    'description': """
        ================================================
        Odoo Core Custom Module
        ================================================

        This module serves as the foundation for all custom business logic,
        views, reports, and workflows for the ERP implementation.

        Key Dependencies:
        - Purchase Management
        - Sales Management
        - Inventory (Stock)
        - Invoicing (Account)
        - Manufacturing (MRP)
    """,
    'author': 'Custom Development Team',
    'website': '',
    'license': 'LGPL-3',
    'depends': [
        'purchase',
        'sale_management',
        'stock',
        'account',
        'mrp',
    ],
    'data': [
        # Security
        # 'security/ir.model.access.csv',

        # Views
        # 'views/example_views.xml',

        # Reports
        # 'reports/example_report.xml',

        # Data
        # 'data/example_data.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
