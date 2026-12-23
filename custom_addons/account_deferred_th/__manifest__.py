# -*- coding: utf-8 -*-
{
    'name': 'Deferred Revenue & Expense (รายได้รอตัดบัญชี / ค่าใช้จ่ายจ่ายล่วงหน้า)',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'ทยอยรับรู้รายได้รับล่วงหน้าและตัดค่าใช้จ่ายจ่ายล่วงหน้ารายเดือนอัตโนมัติ',
    'description': """
ทยอยรับรู้รายได้ / ค่าใช้จ่ายรายเดือนแบบอัตโนมัติ (ทดแทนฟีเจอร์ Deferred ของ Enterprise)
""",
    'author': 'Custom Development Team',
    'license': 'LGPL-3',
    'depends': ['account'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence_cron.xml',
        'views/account_deferral_views.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
}
