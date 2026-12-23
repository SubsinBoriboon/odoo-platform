# -*- coding: utf-8 -*-
{
    'name': 'Thai WHT Summary Report (สรุปภาษีหัก ณ ที่จ่าย)',
    'version': '17.0.1.0.0',
    'summary': 'รายงานสรุปภาษีหัก ณ ที่จ่ายรายเดือน สำหรับยื่น ภ.ง.ด.1 / ภ.ง.ด.3 / ภ.ง.ด.53',
    'description': """
รายงานสรุปภาษีหัก ณ ที่จ่าย (WHT Summary Report)
====================================================

รวบรวมรายการหัก ณ ที่จ่ายจากทั้ง "การชำระเงิน" (account.payment) และ
"เช็คจ่าย" (account.cheque) ที่กรอกข้อมูล WHT ไว้ มาสรุปเป็นรายงาน
เดียว แยกตามแบบยื่น (ภ.ง.ด.1 / ภ.ง.ด.3 / ภ.ง.ด.53) พร้อมยอดฐานภาษี
และจำนวนภาษีที่หักไว้แต่ละราย — ใช้ประกอบการยื่นแบบรายเดือนกับ
กรมสรรพากร (แยกคนละแบบฟอร์มกับ ภ.พ.30 ซึ่งเป็นภาษีมูลค่าเพิ่ม ดูได้
จากโมดูล account_tax_report_th)

อ่านข้อมูลอย่างเดียว (SQL View) ไม่มีการเขียน/แก้ไขข้อมูลบัญชีใด ๆ
    """,
    'category': 'Accounting/Localizations',
    'depends': ['account', 'thai_accounting_extensions'],
    'data': [
        'security/ir.model.access.csv',
        'views/account_wht_report_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
