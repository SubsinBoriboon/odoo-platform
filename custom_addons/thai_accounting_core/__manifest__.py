# -*- coding: utf-8 -*-
# Part of Thai Accounting Core. See LICENSE file for full copyright and licensing details.
{
    'name': 'Thai Accounting Core (ระบบบัญชีไทย)',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Transform Odoo Community Invoicing into a full Thai Accounting system',
    'description': """
        ================================================================
        Thai Accounting Core — ระบบบัญชีไทยเต็มรูปแบบ
        ================================================================

        This bridge module transforms the default Odoo Community
        "ออกใบแจ้งหนี้" (Invoicing) module into a full-featured
        "บัญชี" (Accounting) system equivalent to Odoo Enterprise.

        Features:
        ---------
        * Renames top-level menu to "บัญชี" (Accounting)
        * Adds structured submenus:
          - รายการบัญชี (Journal Entries)
          - สมุดรายวัน (Journals)
          - ผังบัญชี (Chart of Accounts)
          - การกระทบยอด (Bank Reconciliation) via OCA
          - สินทรัพย์ (Asset Management) via OCA
          - รายงานทางการเงิน (Financial Reports) via OCA
        * Integrates Thai localization (Baht text conversion)
        * Full access for Accountant and Adviser groups

        OCA Dependencies:
        -----------------
        * account_financial_report (Balance Sheet, P&L, Trial Balance, GL)
        * account_reconcile_oca (Bank Statement Reconciliation)
        * account_asset_management (Fixed Assets & Depreciation)
        * l10n_th_amount_to_text (Thai Baht text conversion)
    """,
    'author': 'Custom Development Team',
    'website': '',
    'license': 'LGPL-3',

    'depends': [
        # Odoo Core
        'account',

        # OCA — Financial Reporting
        'account_financial_report',

        # OCA — Bank Reconciliation
        'account_reconcile_oca',

        # OCA — Asset Management
        'account_asset_management',

        # OCA — Thai Localization
        'l10n_th_amount_to_text',
    ],

    'data': [
        # Menu restructuring
        'views/menu_views.xml',
    ],

    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
