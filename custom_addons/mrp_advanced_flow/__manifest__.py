# -*- coding: utf-8 -*-
{
    'name': 'MRP Advanced Flow (การผลิตขั้นสูง)',
    'version': '17.0.1.0.0',
    'category': 'Manufacturing',
    'summary': 'Advanced product specs, legacy migration IDs, and React Flow API hooks for MRP',
    'description': """
        ================================================================
        MRP Advanced Flow — การผลิตขั้นสูง
        ================================================================

        Extends standard Odoo 17 MRP with:

        1. Advanced Product Specifications
           - Material component details, exact weight (grams)
           - Brand category (Graspifier, Groundsplay, Scramkey)

        2. Legacy Data Migration Support
           - legacy_migration_id on BOM and Product for 54-company
             MS Access / MySQL data import mapping

        3. Timecycle & Flow Control Integration
           - react_flow_node_id and external_timecycle_sync fields
           - JSON API controller routes for external Next.js / React Flow
             frontend to trigger state changes and timecycle updates
    """,
    'author': 'Custom Development Team',
    'website': '',
    'license': 'LGPL-3',

    'depends': [
        'mrp',
        'product',
    ],

    'data': [
        # Views
        'views/product_template_views.xml',
        'views/mrp_bom_views.xml',
        'views/mrp_production_views.xml',
    ],

    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
