# -*- coding: utf-8 -*-
from odoo import fields, models


class GeneralLedgerReportWizard(models.TransientModel):
    """ตั้งค่าเริ่มต้นให้ดู "เฉพาะบัญชีลูกหนี้" และ "เฉพาะบัญชีเจ้าหนี้"
    ติ๊กไว้ทั้งคู่ตั้งแต่เปิดหน้าต่างครั้งแรก — ผู้ใช้ทั่วไปมักอยากเห็นทั้ง
    สองฝั่งพร้อมกันอยู่แล้ว ไม่ต้องมานั่งติ๊กเองทุกครั้ง (และสำหรับ "รายการ
    ค้างชำระ" การไม่ติ๊กเลยจะทำให้ฟิลด์ "Filter accounts" ว่างเปล่าและ
    ออกรายงานไม่ได้เลย เพราะฟิลด์นั้นบังคับต้องมีค่า)
    """
    _inherit = 'general.ledger.report.wizard'

    receivable_accounts_only = fields.Boolean(default=True)
    payable_accounts_only = fields.Boolean(default=True)


class TrialBalanceReportWizard(models.TransientModel):
    _inherit = 'trial.balance.report.wizard'

    receivable_accounts_only = fields.Boolean(default=True)
    payable_accounts_only = fields.Boolean(default=True)


class AgedPartnerBalanceReportWizard(models.TransientModel):
    _inherit = 'aged.partner.balance.report.wizard'

    receivable_accounts_only = fields.Boolean(default=True)
    payable_accounts_only = fields.Boolean(default=True)


class OpenItemsReportWizard(models.TransientModel):
    _inherit = 'open.items.report.wizard'

    receivable_accounts_only = fields.Boolean(default=True)
    payable_accounts_only = fields.Boolean(default=True)
