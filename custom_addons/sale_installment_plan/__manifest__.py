# -*- coding: utf-8 -*-
{
    'name': 'Sale Installment Plan (แบ่งงวดการชำระเงิน)',
    'version': '17.0.1.0.0',
    'category': 'Sales',
    'summary': 'ตั้งแผนแบ่งงวดการชำระเงินล่วงหน้าในใบสั่งขาย แล้วออกใบแจ้งหนี้ทีละงวดตามแผน',
    'description': """
        Sale Installment Plan — แผนแบ่งงวดการชำระเงิน
        ==================================================
        Odoo มาตรฐานรองรับแค่ "เงินดาวน์" (กดออกใบแจ้งหนี้ทีละครั้งเอง)
        โมดูลนี้เพิ่มความสามารถ:
          - ตั้งแผนแบ่งงวดล่วงหน้าในใบสั่งขาย (กี่งวด, งวดละกี่ %, ครบกำหนดวันไหน)
          - ออกใบแจ้งหนี้ทีละงวดตามแผน ด้วยปุ่มเดียว (ใช้กลไกเงินดาวน์ % ของ Odoo เดิม)
          - ติดตามได้ว่างวดไหนออกใบแจ้งหนี้แล้ว/ยัง และผูกกับใบแจ้งหนี้จริง
    """,
    'author': 'Custom Development Team',
    'license': 'LGPL-3',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/sale_installment_generate_wizard_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
