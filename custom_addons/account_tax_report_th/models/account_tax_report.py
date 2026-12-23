# -*- coding: utf-8 -*-
from odoo import fields, models, tools


class TaxReportMixin(models.AbstractModel):
    """โครงสร้างร่วมของรายงานภาษีซื้อ/ภาษีขาย — อ่านอย่างเดียว (SQL View)

    ดึงเฉพาะ "รายการบันทึกบัญชีที่เป็นตัวภาษีเอง" (tax_line_id ไม่ว่าง)
    จากบิล/ใบแจ้งหนี้ที่ยืนยันแล้ว (state='posted') เท่านั้น — 1 แถว
    ต่อ 1 อัตราภาษีต่อ 1 เอกสาร (ปกติมีแค่ VAT 7% อัตราเดียวต่อใบ)

    ใบลดหนี้ (refund) จะได้ tax_amount / tax_base_amount เป็นค่าติดลบ
    โดยอัตโนมัติ เพื่อให้ยอดรวมรายเดือนหักลบกันถูกต้องทันที
    """
    _name = 'account.tax.report.mixin'
    _description = 'โครงสร้างร่วมรายงานภาษี'
    _auto = False
    _order = 'invoice_date desc, id desc'

    move_id = fields.Many2one('account.move', string='เอกสารบัญชี', readonly=True)
    invoice_date = fields.Date(string='วันที่ใบกำกับภาษี', readonly=True)
    name = fields.Char(string='เลขที่เอกสาร', readonly=True)
    ref = fields.Char(string='เลขที่ใบกำกับภาษี (อ้างอิง)', readonly=True)
    move_type = fields.Selection(
        selection=[
            ('in_invoice', 'บิลผู้จำหน่าย'), ('in_refund', 'ใบลดหนี้ผู้จำหน่าย'),
            ('out_invoice', 'ใบแจ้งหนี้ลูกค้า'), ('out_refund', 'ใบลดหนี้ลูกค้า'),
        ],
        string='ประเภทเอกสาร', readonly=True,
    )
    partner_id = fields.Many2one('res.partner', string='คู่ค้า', readonly=True)
    partner_vat = fields.Char(string='เลขประจำตัวผู้เสียภาษี', readonly=True)
    company_id = fields.Many2one('res.company', string='บริษัท', readonly=True)
    tax_id = fields.Many2one('account.tax', string='ภาษี', readonly=True)
    tax_base_amount = fields.Monetary(string='มูลค่าฐานภาษี', currency_field='company_currency_id', readonly=True)
    tax_amount = fields.Monetary(string='จำนวนภาษี', currency_field='company_currency_id', readonly=True)
    company_currency_id = fields.Many2one('res.currency', string='สกุลเงิน', readonly=True)

    _move_types = ()  # override ในโมเดลลูก

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        move_types = "', '".join(self._move_types)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
                SELECT
                    aml.id AS id,
                    am.id AS move_id,
                    am.invoice_date AS invoice_date,
                    am.name AS name,
                    am.ref AS ref,
                    am.move_type AS move_type,
                    am.partner_id AS partner_id,
                    partner.vat AS partner_vat,
                    am.company_id AS company_id,
                    aml.company_currency_id AS company_currency_id,
                    aml.tax_line_id AS tax_id,
                    CASE WHEN am.move_type IN ('in_refund', 'out_refund')
                         THEN -ABS(aml.tax_base_amount)
                         ELSE ABS(aml.tax_base_amount)
                    END AS tax_base_amount,
                    CASE WHEN am.move_type IN ('in_refund', 'out_refund')
                         THEN -ABS(aml.balance)
                         ELSE ABS(aml.balance)
                    END AS tax_amount
                FROM account_move_line aml
                JOIN account_move am ON am.id = aml.move_id
                LEFT JOIN res_partner partner ON partner.id = am.partner_id
                WHERE aml.tax_line_id IS NOT NULL
                  AND am.state = 'posted'
                  AND am.move_type IN ('{move_types}')
            )
        """)


class PurchaseTaxReport(models.Model):
    """รายงานภาษีซื้อ (Purchase/Input VAT Report) — สำหรับยื่น ภ.พ.30"""
    _name = 'purchase.tax.report'
    _inherit = 'account.tax.report.mixin'
    _description = 'รายงานภาษีซื้อ (Purchase Tax Report)'
    _auto = False
    _move_types = ('in_invoice', 'in_refund')


class SaleTaxReport(models.Model):
    """รายงานภาษีขาย (Sales/Output VAT Report) — สำหรับยื่น ภ.พ.30"""
    _name = 'sale.tax.report'
    _inherit = 'account.tax.report.mixin'
    _description = 'รายงานภาษีขาย (Sales Tax Report)'
    _auto = False
    _move_types = ('out_invoice', 'out_refund')
