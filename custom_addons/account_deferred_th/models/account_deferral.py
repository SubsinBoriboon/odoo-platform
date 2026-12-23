# -*- coding: utf-8 -*-
import calendar
from dateutil.relativedelta import relativedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class AccountDeferral(models.Model):
    _name = 'account.deferral'
    _description = 'ตารางทยอยรับรู้รายได้/ค่าใช้จ่าย'
    _inherit = ['mail.thread']
    _order = 'start_date desc, id desc'

    name = fields.Char('เลขที่', default='/', readonly=True, copy=False)
    deferral_type = fields.Selection(
        [('revenue', 'รายได้รอตัดบัญชี (รับเงินล่วงหน้า)'),
         ('expense', 'ค่าใช้จ่ายจ่ายล่วงหน้า')],
        string='ประเภท', required=True, default='revenue', tracking=True)
    description = fields.Char('รายละเอียด', required=True, tracking=True)
    company_id = fields.Many2one('res.company', 'บริษัท', required=True,
                                 default=lambda s: s.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')
    source_move_id = fields.Many2one(
        'account.move', 'เอกสารต้นทาง (ใบแจ้งหนี้/ใบวางบิลซื้อ)',
        domain="[('state','=','posted'),('move_type','in',('out_invoice','in_invoice','out_refund','in_refund')),('company_id','=',company_id)]")
    partner_id = fields.Many2one('res.partner', 'คู่ค้า')
    total_amount = fields.Monetary('ยอดรวมที่ต้องทยอยรับรู้', required=True, tracking=True)
    start_date = fields.Date('เริ่มรับรู้ตั้งแต่เดือน', required=True,
                             default=fields.Date.context_today)
    months = fields.Integer('จำนวนเดือน', default=12, required=True)
    deferral_account_id = fields.Many2one(
        'account.account', 'บัญชีพัก (รายได้รับล่วงหน้า / ค่าใช้จ่ายจ่ายล่วงหน้า)',
        required=True, domain="[('deprecated','=',False),('company_id','=',company_id)]")
    recognition_account_id = fields.Many2one(
        'account.account', 'บัญชีรายได้ / ค่าใช้จ่ายที่จะรับรู้',
        required=True, domain="[('deprecated','=',False),('company_id','=',company_id)]")
    journal_id = fields.Many2one(
        'account.journal', 'สมุดรายวัน', required=True,
        domain="[('type','=','general'),('company_id','=',company_id)]",
        default=lambda s: s.env['account.journal'].search(
            [('type', '=', 'general'), ('company_id', '=', s.env.company.id)], limit=1))
    reclass_original = fields.Boolean(
        'ย้ายยอดจากบัญชีเดิมเข้าบัญชีพักตอนยืนยัน', default=True,
        help='เปิดไว้ถ้าเอกสารต้นทางบันทึกเข้าบัญชีรายได้/ค่าใช้จ่ายไปแล้วทั้งก้อน ระบบจะสร้างรายการย้ายยอดเข้าบัญชีพักก่อน '
             'ปิดไว้ถ้าเอกสารต้นทางบันทึกเข้าบัญชีพักอยู่แล้ว')
    state = fields.Selection(
        [('draft', 'ร่าง'), ('running', 'กำลังทยอยรับรู้'),
         ('done', 'รับรู้ครบแล้ว'), ('cancel', 'ยกเลิก')],
        default='draft', tracking=True, string='สถานะ')
    line_ids = fields.One2many('account.deferral.line', 'deferral_id', 'ตารางงวด')
    reclass_move_id = fields.Many2one('account.move', 'รายการย้ายยอดเริ่มต้น', readonly=True, copy=False)
    posted_amount = fields.Monetary('รับรู้แล้ว', compute='_compute_amounts', store=True)
    remaining_amount = fields.Monetary('คงเหลือรอรับรู้', compute='_compute_amounts', store=True)

    @api.depends('line_ids.amount', 'line_ids.move_id.state', 'total_amount')
    def _compute_amounts(self):
        for rec in self:
            posted = sum(l.amount for l in rec.line_ids
                         if l.move_id and l.move_id.state == 'posted')
            rec.posted_amount = posted
            rec.remaining_amount = rec.total_amount - posted

    @api.onchange('source_move_id')
    def _onchange_source_move_id(self):
        move = self.source_move_id
        if not move:
            return
        self.partner_id = move.partner_id
        self.total_amount = abs(move.amount_untaxed_signed)
        self.start_date = move.invoice_date or move.date
        self.deferral_type = 'revenue' if move.move_type in ('out_invoice', 'out_refund') else 'expense'
        lines = move.invoice_line_ids.filtered(lambda l: l.display_type == 'product')
        if lines:
            self.recognition_account_id = lines[0].account_id
            self.description = self.description or lines[0].name

    @api.constrains('months', 'total_amount')
    def _check_values(self):
        for rec in self:
            if rec.months < 1:
                raise UserError(_('จำนวนเดือนต้องมากกว่า 0'))
            if rec.total_amount <= 0:
                raise UserError(_('ยอดรวมต้องมากกว่า 0'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', '/') == '/':
                vals['name'] = self.env['ir.sequence'].next_by_code('account.deferral') or '/'
        return super().create(vals_list)

    def unlink(self):
        if any(r.state not in ('draft', 'cancel') for r in self):
            raise UserError(_('ลบได้เฉพาะรายการที่เป็นร่างหรือยกเลิกแล้ว'))
        return super().unlink()

    def action_compute_schedule(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('คำนวณตารางใหม่ได้เฉพาะสถานะร่าง'))
            rec.line_ids.unlink()
            per = rec.currency_id.round(rec.total_amount / rec.months)
            first = rec.start_date.replace(day=1)
            vals, allocated = [], 0.0
            for i in range(rec.months):
                month = first + relativedelta(months=i)
                last_day = calendar.monthrange(month.year, month.month)[1]
                amount = per if i < rec.months - 1 else rec.currency_id.round(rec.total_amount - allocated)
                allocated += amount
                vals.append({'deferral_id': rec.id, 'date': month.replace(day=last_day), 'amount': amount})
            self.env['account.deferral.line'].create(vals)

    def _move_vals(self, date, amount, ref, reclass):
        self.ensure_one()
        is_rev = self.deferral_type == 'revenue'
        # ย้ายยอดเริ่มต้น: รายได้ Dr รายได้/Cr พัก ; ค่าใช้จ่าย Dr พัก/Cr ค่าใช้จ่าย
        # งวดรายเดือนกลับด้านกัน
        debit_acc = self.recognition_account_id if is_rev else self.deferral_account_id
        credit_acc = self.deferral_account_id if is_rev else self.recognition_account_id
        if not reclass:
            debit_acc, credit_acc = credit_acc, debit_acc
        common = {'name': ref, 'partner_id': self.partner_id.id}
        return {
            'move_type': 'entry', 'date': date, 'ref': ref, 'journal_id': self.journal_id.id,
            'company_id': self.company_id.id,
            'line_ids': [
                (0, 0, dict(common, account_id=debit_acc.id, debit=amount, credit=0.0)),
                (0, 0, dict(common, account_id=credit_acc.id, debit=0.0, credit=amount)),
            ],
        }

    def action_confirm(self):
        for rec in self:
            if rec.state != 'draft':
                continue
            if not rec.line_ids:
                rec.action_compute_schedule()
            if rec.reclass_original:
                move = self.env['account.move'].create(
                    rec._move_vals(rec.start_date, rec.total_amount,
                                   '%s - ย้ายยอดเข้าบัญชีพัก' % rec.name, reclass=True))
                move.action_post()
                rec.reclass_move_id = move
            rec.state = 'running'
            rec.action_post_due()

    def action_post_due(self):
        today = fields.Date.context_today(self)
        for rec in self:
            if rec.state != 'running':
                continue
            for line in rec.line_ids.filtered(lambda l: not l.move_id and l.date <= today):
                line._post()
            if all(l.move_id for l in rec.line_ids):
                rec.state = 'done'

    @api.model
    def _cron_post_due(self):
        self.search([('state', '=', 'running')]).action_post_due()

    def action_cancel(self):
        for rec in self:
            if any(l.move_id for l in rec.line_ids):
                raise UserError(_('มีงวดที่ผ่านรายการบัญชีไปแล้ว ยกเลิกไม่ได้ กรุณากลับรายการที่เกี่ยวข้องด้วยตนเองก่อน'))
            if rec.reclass_move_id:
                if rec.reclass_move_id.state == 'posted':
                    rec.reclass_move_id.button_draft()
                rec.reclass_move_id.button_cancel()
            rec.state = 'cancel'

    def action_reset_draft(self):
        self.filtered(lambda r: r.state == 'cancel').write({'state': 'draft', 'reclass_move_id': False})


class AccountDeferralLine(models.Model):
    _name = 'account.deferral.line'
    _description = 'งวดทยอยรับรู้'
    _order = 'date, id'

    deferral_id = fields.Many2one('account.deferral', required=True, ondelete='cascade')
    date = fields.Date('วันที่รับรู้', required=True)
    amount = fields.Monetary('จำนวนเงิน', required=True, currency_field='currency_id')
    currency_id = fields.Many2one(related='deferral_id.currency_id')
    move_id = fields.Many2one('account.move', 'รายการบัญชี', readonly=True, copy=False)
    state = fields.Selection(
        [('pending', 'รอรับรู้'), ('posted', 'รับรู้แล้ว')],
        compute='_compute_state', string='สถานะ')

    @api.depends('move_id.state')
    def _compute_state(self):
        for line in self:
            line.state = 'posted' if line.move_id and line.move_id.state == 'posted' else 'pending'

    def _post(self):
        for line in self:
            d = line.deferral_id
            ref = '%s - %s' % (d.name, line.date.strftime('%m/%Y'))
            move = self.env['account.move'].create(d._move_vals(line.date, line.amount, ref, reclass=False))
            move.action_post()
            line.move_id = move

    def action_post_now(self):
        for line in self:
            if line.deferral_id.state != 'running':
                raise UserError(_('ต้องยืนยันรายการก่อน'))
            if not line.move_id:
                line._post()
            line.deferral_id.action_post_due()
            if all(l.move_id for l in line.deferral_id.line_ids):
                line.deferral_id.state = 'done'
