# -*- coding: utf-8 -*-
from odoo import fields, models, tools


class AccountWhtReport(models.Model):
    """รายงานสรุปภาษีหัก ณ ที่จ่าย (WHT Summary Report)

    รวมรายการ WHT จากทั้ง "การชำระเงิน" (account.payment) และ
    "เช็คจ่าย" (account.cheque) เข้าด้วยกันเป็นรายงานเดียว — อ่านอย่าง
    เดียว (SQL View UNION ALL) ไม่มีการเขียน/แก้ไขข้อมูลบัญชีใด ๆ

    นับเฉพาะรายการที่ "จ่ายเงินแล้วจริง" เท่านั้น:
      - account.payment: state = 'posted'
      - account.cheque: state ใน ('holding', 'cleared') คือออกเช็คให้
        คู่ค้าไปแล้ว (ไม่นับเช็คที่ยังเป็นร่างหรือถูกยกเลิก)
    และต้องมีการกรอกจำนวนภาษีหัก ณ ที่จ่ายไว้จริง (wht_amount <> 0)

    หมายเหตุ: id ของเช็คถูกบวกด้วยค่าคงที่ 1,000,000,000 เพื่อไม่ให้
    เลข id ชนกับ id ของ account.payment เมื่อรวมสองตารางเข้าด้วยกัน
    """
    _name = 'account.wht.report'
    _description = 'รายงานสรุปภาษีหัก ณ ที่จ่าย (WHT Summary Report)'
    _auto = False
    _order = 'wht_date desc, id desc'

    source_model = fields.Selection(
        selection=[('payment', 'การชำระเงิน'), ('cheque', 'เช็คจ่าย')],
        string='ที่มา', readonly=True,
    )
    doc_name = fields.Char(string='เลขที่เอกสาร', readonly=True)
    payment_id = fields.Many2one('account.payment', string='การชำระเงิน', readonly=True)
    cheque_id = fields.Many2one('account.cheque', string='เช็ค', readonly=True)
    wht_date = fields.Date(string='วันที่หนังสือรับรอง', readonly=True)
    partner_id = fields.Many2one('res.partner', string='ผู้จำหน่าย', readonly=True)
    partner_vat = fields.Char(string='เลขประจำตัวผู้เสียภาษี', readonly=True)
    wht_reference = fields.Char(string='เลขที่หนังสือรับรอง', readonly=True)
    wht_pnd_type = fields.Selection(
        selection=[('pnd1', 'ภ.ง.ด. 1'), ('pnd3', 'ภ.ง.ด. 3'), ('pnd53', 'ภ.ง.ด. 53')],
        string='แบบยื่น', readonly=True,
    )
    wht_income_type = fields.Selection(
        selection=[
            ('1', '1. เงินเดือน ค่าจ้าง (มาตรา 40(1))'),
            ('2', '2. ค่านายหน้า (มาตรา 40(2))'),
            ('3', '3. ค่าลิขสิทธิ์ (มาตรา 40(3))'),
            ('4a', '4a. ดอกเบี้ย (มาตรา 40(4)ก)'),
            ('4b', '4b. เงินปันผล (มาตรา 40(4)ข)'),
            ('5', '5. ค่าเช่าทรัพย์สิน (มาตรา 40(5))'),
            ('6', '6. ค่าวิชาชีพอิสระ (มาตรา 40(6))'),
            ('7', '7. ค่ารับเหมา (มาตรา 40(7))'),
            ('8', '8. ค่าบริการ/อื่นๆ (มาตรา 40(8))'),
        ],
        string='ประเภทเงินได้', readonly=True,
    )
    wht_tax_id = fields.Many2one('account.tax', string='อัตราภาษี', readonly=True)
    company_id = fields.Many2one('res.company', string='บริษัท', readonly=True)
    company_currency_id = fields.Many2one('res.currency', string='สกุลเงิน', readonly=True)
    wht_base_amount = fields.Monetary(string='ฐานภาษี', currency_field='company_currency_id', readonly=True)
    wht_amount = fields.Monetary(string='จำนวนภาษีหัก ณ ที่จ่าย', currency_field='company_currency_id', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW account_wht_report AS (
                SELECT
                    ap.id AS id,
                    'payment' AS source_model,
                    am.name AS doc_name,
                    ap.id AS payment_id,
                    NULL::integer AS cheque_id,
                    ap.wht_date AS wht_date,
                    ap.partner_id AS partner_id,
                    partner.vat AS partner_vat,
                    ap.wht_reference AS wht_reference,
                    ap.wht_pnd_type AS wht_pnd_type,
                    ap.wht_income_type AS wht_income_type,
                    ap.wht_tax_id AS wht_tax_id,
                    am.company_id AS company_id,
                    ap.currency_id AS company_currency_id,
                    ap.wht_base_amount AS wht_base_amount,
                    ap.wht_amount AS wht_amount
                FROM account_payment ap
                JOIN account_move am ON am.id = ap.move_id
                LEFT JOIN res_partner partner ON partner.id = ap.partner_id
                WHERE am.state = 'posted'
                  AND ap.wht_amount IS NOT NULL AND ap.wht_amount <> 0

                UNION ALL

                SELECT
                    ac.id + 1000000000 AS id,
                    'cheque' AS source_model,
                    ac.name AS doc_name,
                    NULL::integer AS payment_id,
                    ac.id AS cheque_id,
                    ac.wht_date AS wht_date,
                    ac.partner_id AS partner_id,
                    partner.vat AS partner_vat,
                    ac.wht_reference AS wht_reference,
                    ac.wht_pnd_type AS wht_pnd_type,
                    ac.wht_income_type AS wht_income_type,
                    ac.wht_tax_id AS wht_tax_id,
                    ac.company_id AS company_id,
                    ac.currency_id AS company_currency_id,
                    ac.wht_base_amount AS wht_base_amount,
                    ac.wht_amount AS wht_amount
                FROM account_cheque ac
                LEFT JOIN res_partner partner ON partner.id = ac.partner_id
                WHERE ac.state IN ('holding', 'cleared')
                  AND ac.cheque_type = 'outbound'
                  AND ac.wht_amount IS NOT NULL AND ac.wht_amount <> 0
            )
        """)
