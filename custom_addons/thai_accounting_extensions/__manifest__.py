# -*- coding: utf-8 -*-
{
    'name': 'Thai Accounting Extensions (ส่วนต่อขยายบัญชีไทย)',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'WHT, Billing Notes, and Post-dated Cheques for Thai accounting',
    'description': """
        ================================================================
        Thai Accounting Extensions — ส่วนต่อขยายบัญชีไทย
        ================================================================

        Custom-built features missing from OCA for Odoo 17 Community:

        1. Withholding Tax (ภาษีหัก ณ ที่จ่าย)
           - WHT fields on Payment form
           - 50 ทวิ certificate report (QWeb PDF)

        2. Billing Note (ใบวางบิล)
           - Group unpaid invoices into billing documents
           - Billing Note report (QWeb PDF)

        3. Post-dated Cheque (เช็ครับ-เช็คจ่าย)
           - Cheque register with state machine
           - Auto journal entry on clearing
    """,
    'author': 'Custom Development Team',
    'website': '',
    'license': 'LGPL-3',

    'depends': [
        'account',
        'account_asset_management',
        'account_financial_report',
    ],

    'data': [
        # Security
        'security/ir.model.access.csv',

        # Data
        'data/sequence_data.xml',
        'data/menu_labels_th.xml',

        # Views
        'views/account_tax_views.xml',
        'views/account_payment_wht_views.xml',
        'views/account_billing_note_views.xml',
        'views/account_cheque_views.xml',
        'views/account_asset_th_labels.xml',
        'views/account_financial_report_th_labels.xml',
        'views/menu_views.xml',

        # Reports
        'reports/report_actions.xml',
        'reports/wht_certificate_report.xml',
        'reports/billing_note_report.xml',
    ],

    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
