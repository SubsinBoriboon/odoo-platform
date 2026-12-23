# -*- coding: utf-8 -*-
{
    'name': 'Kit Reservation Report (รายงานค้างจองสินค้าชุด)',
    'version': '17.0.1.0.0',
    'category': 'Inventory/Reporting',
    'summary': 'รายงานสินค้าชุด (Kit) ที่ยังค้างจอง เนื่องจากชิ้นส่วนย่อยขาด',
    'description': """
        ================================================================
        Kit Reservation Report — รายงานค้างจองสินค้าชุด
        ================================================================

        แก้ปัญหา: เมื่อขาย/ซื้อสินค้าชุด (Kit / BoM ประเภท Phantom)
        ระบบจะจองที่ระดับชิ้นส่วนย่อยเท่านั้น ไม่มีรายงานสรุปว่า
        "สินค้าชุดตัวไหนบ้างที่ยังค้างส่ง เพราะชิ้นส่วนย่อยตัวไหนขาด"

        โมดูลนี้เพิ่มรายงาน (SQL View — อ่านอย่างเดียว ไม่แก้ไขข้อมูลเดิม)
        ที่ดึงข้อมูลจาก stock.move ที่เกิดจากการแตก BoM (bom_line_id)
        มาแสดงเทียบ "สินค้าชุดต้นทาง" กับ "ชิ้นส่วนย่อยที่ขาด/พร้อม"

        ไม่มีการแก้ไขโมดูลอื่นใด — ปลอดภัย ไม่กระทบการทำงานเดิม
    """,
    'author': 'Custom Development Team',
    'website': '',
    'license': 'LGPL-3',

    'depends': [
        'stock',
        'mrp',
        'sale',
        'purchase',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/stock_kit_reservation_report_views.xml',
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
}
