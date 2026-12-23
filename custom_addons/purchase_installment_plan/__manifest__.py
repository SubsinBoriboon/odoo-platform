# -*- coding: utf-8 -*-
{
    'name': 'Purchase Installment Plan (แบ่งงวดการจ่ายเงินฝั่งซื้อ)',
    'version': '17.0.1.0.0',
    'category': 'Purchase',
    'summary': 'ตั้งแผนแบ่งงวดการจ่ายเงินล่วงหน้าในใบสั่งซื้อ แล้วออกบิลทีละงวดตามแผน',
    'description': """
        Purchase Installment Plan — แผนแบ่งงวดการจ่ายเงินฝั่งซื้อ
        ==================================================
        Odoo มาตรฐานฝั่งซื้อไม่มีกลไก "เงินดาวน์ %" เหมือนฝั่งขาย
        โมดูลนี้เพิ่มความสามารถที่สมมาตรกับฝั่งขาย:
          - ตั้งแผนแบ่งงวดล่วงหน้าในใบสั่งซื้อ (กี่งวด, งวดละกี่ %, ครบกำหนดวันไหน)
          - ออกบิลทีละงวดตามแผน ด้วยปุ่มเดียว (คัดลอกบัญชี/ภาษีจากบรรทัดสินค้าจริงใน PO
            มาคิดสัดส่วนตาม % ของแต่ละงวด — ไม่ต้องตั้งค่าบัญชีเพิ่ม)
          - ติดตามได้ว่างวดไหนออกบิลแล้ว/ยัง และผูกกับบิลจริง
    """,
    'author': 'Custom Development Team',
    'license': 'LGPL-3',
    'depends': ['purchase'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/purchase_installment_generate_wizard_views.xml',
        'views/purchase_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
