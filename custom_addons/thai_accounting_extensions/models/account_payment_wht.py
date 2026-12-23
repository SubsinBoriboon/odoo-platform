# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class AccountPaymentWHT(models.Model):
    """Extend account.payment with Withholding Tax (WHT) fields for Thai accounting."""
    _inherit = 'account.payment'

    # ─── WHT Fields ──────────────────────────────────────────────────
    wht_tax_id = fields.Many2one(
        'account.tax',
        string='อัตราภาษีหัก ณ ที่จ่าย (WHT Rate)',
        domain=[('type_tax_use', '=', 'purchase')],
        help='Select the withholding tax rate to apply (e.g., 1%, 2%, 3%, 5%)',
    )
    wht_base_amount = fields.Monetary(
        string='ฐานภาษี (WHT Base)',
        currency_field='currency_id',
        help='ยอดที่ใช้คำนวณภาษีหัก ณ ที่จ่าย — ต้องเป็นยอด "ก่อนภาษีมูลค่าเพิ่ม" '
             'เสมอ (ตามประมวลรัษฎากร) กรุณากรอกเอง อย่าใช้ยอดที่รวม VAT แล้ว',
    )
    wht_amount = fields.Monetary(
        string='จำนวนภาษีหัก ณ ที่จ่าย (WHT Amount)',
        currency_field='currency_id',
        compute='_compute_wht_amount',
        store=True,
        readonly=False,
        help='Withholding tax amount to be deducted from payment',
    )
    wht_reference = fields.Char(
        string='เลขที่หนังสือรับรอง (WHT Cert. No.)',
        copy=False,
        help='Reference number for the WHT certificate (50 ทวิ)',
    )
    wht_date = fields.Date(
        string='วันที่หนังสือรับรอง (WHT Cert. Date)',
        copy=False,
        default=fields.Date.context_today,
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
        string='ประเภทเงินได้ (Income Type)',
        help='Type of income per Thai Revenue Code Section 40',
    )
    wht_pnd_type = fields.Selection(
        selection=[
            ('pnd1', 'ภ.ง.ด. 1'),
            ('pnd3', 'ภ.ง.ด. 3'),
            ('pnd53', 'ภ.ง.ด. 53'),
        ],
        string='แบบยื่น (PND Type)',
        help='Type of PND form for Revenue Department submission',
    )

    # ─── Computed Fields ─────────────────────────────────────────────
    @api.depends('wht_tax_id', 'wht_base_amount')
    def _compute_wht_amount(self):
        for payment in self:
            if payment.wht_tax_id and payment.wht_base_amount:
                # Use the tax rate from the tax record
                tax_amount = payment.wht_tax_id.amount
                payment.wht_amount = abs(
                    payment.wht_base_amount * tax_amount / 100.0
                )
            else:
                payment.wht_amount = 0.0

    # ─── Onchange ────────────────────────────────────────────────────
    # หมายเหตุ: ก่อนหน้านี้เคย default ฐานภาษีมาจาก self.amount (ยอดรวม VAT)
    # ซึ่ง "ผิด" เสมอเมื่อมี VAT เกี่ยวข้อง — ภาษีหัก ณ ที่จ่ายต้องคำนวณจาก
    # ยอดก่อน VAT เท่านั้น เนื่องจาก account.payment ไม่มีข้อมูลแยกภาษี
    # ในตัวเอง (ไม่ผูกกับใบตั้งหนี้ที่แน่นอนตอนกรอก) จึงตัดการ default ที่
    # ผิดออก ให้ผู้ใช้กรอกฐานภาษีเองเสมอ ปลอดภัยกว่าการเดาค่าที่อาจผิด
    @api.onchange('wht_tax_id')
    def _onchange_wht_tax_id(self):
        """ไม่ default ฐานภาษีให้อัตโนมัติอีกต่อไป — ผู้ใช้ต้องกรอกยอด
        ก่อน VAT ด้วยตนเองเสมอ เพื่อป้องกันการคำนวณผิดพลาด"""
        return

    # ─── Accounting Integration ──────────────────────────────────────
    def _prepare_move_line_default_vals(self, write_off_line_vals=None, force_balance=None):
        """ต่อยอดจากรายการบัญชีมาตรฐานของ Odoo (บัญชีธนาคาร + เจ้าหนี้)
        โดยถ้ามีการหัก ณ ที่จ่าย จะ:
          1. ลดยอดบัญชีธนาคาร/เงินสด (liquidity line) ลงตามจำนวนที่หักไว้
             — เพราะเงินสดที่จ่ายจริงน้อยกว่ายอดตั้งหนี้
          2. เพิ่มบรรทัดใหม่ เครดิตเข้าบัญชี "ภาษีหัก ณ ที่จ่ายค้างจ่าย"
             ตามที่ตั้งค่าไว้ที่อัตราภาษีนั้น ๆ (แยกบัญชีตามประเภท)
        บรรทัดเจ้าหนี้ (counterpart) ยังคงเต็มจำนวนเดิม เพื่อให้กระทบยอด
        กับใบตั้งหนี้ได้ครบถ้วนตามปกติ — มีแค่ฝั่งเงินสดที่ถูกแบ่งออก
        """
        line_vals_list = super()._prepare_move_line_default_vals(
            write_off_line_vals=write_off_line_vals, force_balance=force_balance,
        )

        if (
            self.payment_type == 'outbound'
            and self.wht_amount
            and not self.currency_id.is_zero(self.wht_amount)
        ):
            if not self.wht_tax_id or not self.wht_tax_id.wht_payable_account_id:
                raise UserError(_(
                    'กรุณาตั้งค่า "บัญชีภาษีหัก ณ ที่จ่ายค้างจ่าย" ให้กับอัตราภาษี "%s" ก่อน\n'
                    'ไปที่ การตั้งค่า > บัญชี > ภาษี เลือกอัตรานี้ แล้วระบุบัญชีในช่อง '
                    '"บัญชีภาษีหัก ณ ที่จ่ายค้างจ่าย"'
                ) % (self.wht_tax_id.name or ''))

            liquidity_line = next(
                (l for l in line_vals_list if l['account_id'] == self.outstanding_account_id.id),
                None,
            )
            if liquidity_line is None:
                raise UserError(_('ไม่พบบรรทัดบัญชีธนาคาร/เงินสด ไม่สามารถหักภาษี ณ ที่จ่ายได้'))

            wht_amount_currency = self.wht_amount
            wht_balance = self.currency_id._convert(
                wht_amount_currency, self.company_id.currency_id, self.company_id, self.date,
            )

            # ลดยอดบรรทัดธนาคาร/เงินสด ลงตามจำนวนภาษีที่หักไว้
            liquidity_line['amount_currency'] += wht_amount_currency
            if liquidity_line['debit'] > 0:
                liquidity_line['debit'] = max(liquidity_line['debit'] - wht_balance, 0.0)
            if liquidity_line['credit'] > 0:
                liquidity_line['credit'] = max(liquidity_line['credit'] - wht_balance, 0.0)

            # เพิ่มบรรทัดภาษีหัก ณ ที่จ่ายค้างจ่าย (แยกบัญชีตามอัตรา/ประเภท)
            line_vals_list.append({
                'name': _('ภาษีหัก ณ ที่จ่าย: %s') % (self.wht_tax_id.name or ''),
                'date_maturity': self.date,
                'amount_currency': -wht_amount_currency,
                'currency_id': self.currency_id.id,
                'debit': 0.0,
                'credit': wht_balance,
                'partner_id': self.partner_id.id,
                'account_id': self.wht_tax_id.wht_payable_account_id.id,
            })

        return line_vals_list
