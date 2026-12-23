# -*- coding: utf-8 -*-
{
    'name': 'Outstanding Purchase/Sales Order Report (รายงานค้างรับ/ค้างส่ง)',
    'version': '17.0.1.0.0',
    'category': 'Purchase',
    'summary': 'รายงานสรุป PO ที่ยังรับของไม่ครบ และ SO ที่ยังส่งของไม่ครบ',
    'description': """
        รายงานค้างรับ (PO) — สรุปรายการสั่งซื้อที่ยังได้รับสินค้าไม่ครบตามจำนวนที่สั่ง
        รายงานค้างส่ง (SO) — สรุปรายการขายที่ยังส่งสินค้าไม่ครบตามจำนวนที่ลูกค้าสั่ง
    """,
    'author': 'Custom Development Team',
    'license': 'LGPL-3',
    'depends': ['purchase', 'sale', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/purchase_outstanding_report_views.xml',
        'views/sale_outstanding_report_views.xml',
        'views/menu_accounting_shortcut.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
