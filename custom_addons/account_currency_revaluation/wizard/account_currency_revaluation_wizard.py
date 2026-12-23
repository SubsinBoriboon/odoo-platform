# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class AccountCurrencyRevaluationWizard(models.TransientModel):
    """ตัวช่วยแปลงค่าเงินต่างประเทศ (Currency Revaluation)

    หลักการ (ตามมาตรฐานบัญชีทั่วไป — เทียบเท่า Odoo Enterprise
    "Foreign Currency Revaluation"):

    1. ค้นหารายการเดินบัญชี (account.move.line) ที่ยังไม่กระทบยอด
       (reconciled = False) ในบัญชีที่กระทบยอดได้ (reconcile = True)
       ที่เป็นสกุลเงินต่างประเทศ
    2. เทียบ "มูลค่าตามบัญชีเดิม" (amount_residual — ที่อัตราแลกเปลี่ยน
       ตอนเกิดรายการ) กับ "มูลค่าตามอัตราแลกเปลี่ยนล่าสุด" (แปลงจาก
       amount_residual_currency ด้วยอัตรา ณ วันที่เลือก)
    3. ส่วนต่าง = กำไร/ขาดทุนที่ยังไม่เกิดขึ้นจริง (Unrealized)
    4. สร้างรายการบันทึกบัญชี 1 ใบ ปรับมูลค่าบัญชีเดิมให้ตรงกับ
       อัตราล่าสุด โดยลงกำไร/ขาดทุนเข้าบัญชีที่ตั้งค่าไว้แล้วใน
       การตั้งค่า > บัญชี > สกุลเงิน (income/expense_currency_exchange
       _account_id — มีอยู่แล้วในระบบ ไม่ต้องตั้งค่าเพิ่ม)
    5. สร้างรายการกลับรายการ (reversal) ในวันถัดไปให้อัตโนมัติ
       (ปิดได้) เพื่อไม่ให้ยอดคงเหลือเดิมเปลี่ยนแปลงอย่างถาวร —
       เป็นเพียงการรับรู้ผลกระทบชั่วคราว ณ วันที่ปรับปรุงเท่านั้น

    ไม่มีการแก้ไข/ลบ/reconcile รายการเดิมใด ๆ — สร้างรายการบัญชีใหม่
    เท่านั้น และทำงานเมื่อผู้ใช้กดยืนยันเองเท่านั้น (ไม่มีการรันอัตโนมัติ)
    """
    _name = 'account.currency.revaluation.wizard'
    _description = 'ตัวช่วยแปลงค่าเงินต่างประเทศ (Currency Revaluation)'

    company_id = fields.Many2one(
        'res.company', string='บริษัท', required=True,
        default=lambda self: self.env.company,
    )
    company_currency_id = fields.Many2one(
        'res.currency', related='company_id.currency_id', string='สกุลเงินหลัก',
    )
    revaluation_date = fields.Date(
        string='วันที่แปลงค่า (ใช้อัตราแลกเปลี่ยน ณ วันนี้)',
        required=True, default=fields.Date.context_today,
    )
    journal_id = fields.Many2one(
        'account.journal', string='สมุดรายวัน',
        default=lambda self: self.env.company.currency_exchange_journal_id,
    )
    auto_reverse = fields.Boolean(
        string='สร้างรายการกลับรายการอัตโนมัติในวันถัดไป', default=True,
        help='แนะนำให้เปิดไว้เสมอ — ทำให้การปรับมูลค่าครั้งนี้เป็นการรับรู้ผลกระทบ '
             'ชั่วคราวเฉพาะ ณ วันที่แปลงค่าเท่านั้น ไม่กระทบยอดค้างเดิมอย่างถาวร',
    )
    reversal_date = fields.Date(
        string='วันที่กลับรายการ',
        compute='_compute_reversal_date', store=True, readonly=False,
    )
    state = fields.Selection(
        selection=[('draft', 'ร่าง — ยังไม่บันทึก'), ('posted', 'บันทึกบัญชีแล้ว')],
        default='draft', readonly=True,
    )
    line_ids = fields.One2many(
        'account.currency.revaluation.wizard.line', 'wizard_id', string='รายการที่ต้องปรับปรุง',
    )
    total_adjustment = fields.Monetary(
        string='ผลรวมกำไร/(ขาดทุน) ที่ยังไม่เกิดขึ้นจริง',
        compute='_compute_total_adjustment', currency_field='company_currency_id',
    )
    move_id = fields.Many2one('account.move', string='รายการบันทึกบัญชี (ปรับมูลค่า)', readonly=True, copy=False)
    reversal_move_id = fields.Many2one('account.move', string='รายการกลับรายการ', readonly=True, copy=False)

    @api.depends('revaluation_date')
    def _compute_reversal_date(self):
        for wizard in self:
            if wizard.revaluation_date:
                wizard.reversal_date = wizard.revaluation_date + timedelta(days=1)
            else:
                wizard.reversal_date = False

    @api.depends('line_ids.adjustment')
    def _compute_total_adjustment(self):
        for wizard in self:
            wizard.total_adjustment = sum(wizard.line_ids.mapped('adjustment'))

    # ─── Step 1: คำนวณรายการที่ต้องปรับปรุง ──────────────────────────
    def action_compute_lines(self):
        self.ensure_one()
        if self.state == 'posted':
            raise UserError(_('รายการนี้บันทึกบัญชีไปแล้ว ไม่สามารถคำนวณซ้ำได้ กรุณาเปิดตัวช่วยใหม่'))

        self.line_ids.unlink()

        company_currency = self.company_id.currency_id
        move_lines = self.env['account.move.line'].search([
            ('company_id', '=', self.company_id.id),
            ('move_id.state', '=', 'posted'),
            ('account_id.reconcile', '=', True),
            ('currency_id', '!=', False),
            ('currency_id', '!=', company_currency.id),
            ('reconciled', '=', False),
            ('date', '<=', self.revaluation_date),
        ])

        wizard_line_vals = []
        for line in move_lines:
            residual_currency = line.amount_residual_currency
            if line.currency_id.is_zero(residual_currency):
                continue
            residual_company = line.amount_residual
            current_rate_value = line.currency_id._convert(
                residual_currency, company_currency, self.company_id, self.revaluation_date,
            )
            adjustment = current_rate_value - residual_company
            if company_currency.is_zero(adjustment):
                continue
            wizard_line_vals.append((0, 0, {
                'move_line_id': line.id,
                'residual_currency': residual_currency,
                'residual_company_currency': residual_company,
                'current_rate_value': current_rate_value,
                'adjustment': adjustment,
            }))

        self.line_ids = wizard_line_vals

        if not wizard_line_vals:
            raise UserError(_(
                'ไม่พบยอดคงเหลือสกุลเงินต่างประเทศที่ต้องปรับปรุง ณ วันที่ %s '
                '(อาจเป็นเพราะไม่มีรายการค้างชำระ หรืออัตราแลกเปลี่ยนไม่เปลี่ยนแปลง)'
            ) % self.revaluation_date)

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.currency.revaluation.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }

    # ─── Step 2: บันทึกบัญชี ──────────────────────────────────────────
    def action_post(self):
        self.ensure_one()
        if self.state == 'posted':
            raise UserError(_('รายการนี้บันทึกบัญชีไปแล้ว'))
        if not self.line_ids:
            raise UserError(_('กรุณากด "คำนวณรายการ" ก่อนบันทึกบัญชี'))
        if not self.journal_id:
            raise UserError(_('กรุณาระบุสมุดรายวันก่อนบันทึกบัญชี'))

        company_currency = self.company_id.currency_id
        income_account = self.company_id.income_currency_exchange_account_id
        expense_account = self.company_id.expense_currency_exchange_account_id
        if not income_account or not expense_account:
            raise UserError(_(
                'ยังไม่ได้ตั้งค่าบัญชีกำไร/ขาดทุนจากอัตราแลกเปลี่ยน '
                'กรุณาตั้งค่าที่ การตั้งค่า > บัญชี > สกุลเงิน ก่อน'
            ))

        move_line_vals = []
        gain_total = 0.0
        loss_total = 0.0
        for wline in self.line_ids:
            adjustment = wline.adjustment
            if company_currency.is_zero(adjustment):
                continue
            move_line_vals.append((0, 0, {
                'name': _('ปรับมูลค่าอัตราแลกเปลี่ยน - %s') % (wline.move_line_id.move_id.name or ''),
                'account_id': wline.move_line_id.account_id.id,
                'partner_id': wline.move_line_id.partner_id.id,
                'debit': adjustment if adjustment > 0 else 0.0,
                'credit': -adjustment if adjustment < 0 else 0.0,
            }))
            if adjustment > 0:
                gain_total += adjustment
            else:
                loss_total += -adjustment

        if gain_total and not company_currency.is_zero(gain_total):
            move_line_vals.append((0, 0, {
                'name': _('กำไรจากอัตราแลกเปลี่ยน (ยังไม่เกิดขึ้นจริง)'),
                'account_id': income_account.id,
                'debit': 0.0,
                'credit': gain_total,
            }))
        if loss_total and not company_currency.is_zero(loss_total):
            move_line_vals.append((0, 0, {
                'name': _('ขาดทุนจากอัตราแลกเปลี่ยน (ยังไม่เกิดขึ้นจริง)'),
                'account_id': expense_account.id,
                'debit': loss_total,
                'credit': 0.0,
            }))

        if not move_line_vals:
            raise UserError(_('ไม่มีส่วนต่างที่ต้องบันทึก'))

        move = self.env['account.move'].create({
            'move_type': 'entry',
            'journal_id': self.journal_id.id,
            'company_id': self.company_id.id,
            'date': self.revaluation_date,
            'ref': _('การแปลงค่าเงินต่างประเทศ ณ วันที่ %s') % self.revaluation_date,
            'line_ids': move_line_vals,
        })
        move.action_post()

        vals = {'move_id': move.id, 'state': 'posted'}

        if self.auto_reverse:
            reversal = move._reverse_moves(default_values_list=[{
                'date': self.reversal_date,
                'ref': _('กลับรายการปรับมูลค่าอัตราแลกเปลี่ยน ณ วันที่ %s') % self.revaluation_date,
            }])
            reversal.action_post()
            vals['reversal_move_id'] = reversal.id

        self.write(vals)

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.currency.revaluation.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }

    def action_view_move(self):
        self.ensure_one()
        moves = self.move_id + self.reversal_move_id
        return {
            'type': 'ir.actions.act_window',
            'name': _('รายการบันทึกบัญชี'),
            'res_model': 'account.move',
            'view_mode': 'list,form' if len(moves) > 1 else 'form',
            'domain': [('id', 'in', moves.ids)],
            'res_id': moves.id if len(moves) == 1 else False,
        }


class AccountCurrencyRevaluationWizardLine(models.TransientModel):
    _name = 'account.currency.revaluation.wizard.line'
    _description = 'รายการที่ต้องปรับปรุงมูลค่าอัตราแลกเปลี่ยน'

    wizard_id = fields.Many2one('account.currency.revaluation.wizard', ondelete='cascade')
    move_line_id = fields.Many2one('account.move.line', string='รายการเดินบัญชี', readonly=True)
    move_id = fields.Many2one(related='move_line_id.move_id', string='เอกสารต้นทาง', readonly=True)
    account_id = fields.Many2one(related='move_line_id.account_id', string='บัญชี', readonly=True)
    partner_id = fields.Many2one(related='move_line_id.partner_id', string='คู่ค้า', readonly=True)
    currency_id = fields.Many2one(related='move_line_id.currency_id', string='สกุลเงิน', readonly=True)
    company_currency_id = fields.Many2one(related='wizard_id.company_currency_id', readonly=True)

    residual_currency = fields.Monetary(
        string='ยอดคงเหลือ (สกุลต่างประเทศ)', currency_field='currency_id', readonly=True,
    )
    residual_company_currency = fields.Monetary(
        string='มูลค่าตามบัญชีเดิม', currency_field='company_currency_id', readonly=True,
    )
    current_rate_value = fields.Monetary(
        string='มูลค่าตามอัตราล่าสุด', currency_field='company_currency_id', readonly=True,
    )
    adjustment = fields.Monetary(
        string='กำไร/(ขาดทุน) ที่ยังไม่เกิดขึ้นจริง', currency_field='company_currency_id', readonly=True,
    )
