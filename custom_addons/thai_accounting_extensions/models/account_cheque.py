# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class AccountCheque(models.Model):
    """Post-dated Cheque Register (ทะเบียนเช็ค) for Thai accounting."""
    _name = 'account.cheque'
    _description = 'Post-dated Cheque (เช็ครับ-เช็คจ่าย)'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_due asc, id desc'

    # ─── Core Fields ─────────────────────────────────────────────────
    name = fields.Char(
        string='เลขที่เช็ค (Cheque No.)',
        required=True,
        tracking=True,
    )
    cheque_type = fields.Selection(
        selection=[
            ('inbound', 'เช็ครับ (Inbound)'),
            ('outbound', 'เช็คจ่าย (Outbound)'),
        ],
        string='ประเภท (Type)',
        required=True,
        default='inbound',
        tracking=True,
    )
    bank_id = fields.Many2one(
        'res.bank',
        string='ธนาคาร (Bank)',
        required=True,
    )
    bank_account_id = fields.Many2one(
        'res.partner.bank',
        string='บัญชีธนาคาร (Bank Account)',
    )
    amount = fields.Monetary(
        string='จำนวนเงิน (Amount)',
        required=True,
        currency_field='currency_id',
        tracking=True,
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='สกุลเงิน (Currency)',
        default=lambda self: self.env.company.currency_id.id,
    )
    date_issue = fields.Date(
        string='วันที่ออกเช็ค (Issue Date)',
        required=True,
        default=fields.Date.context_today,
    )
    date_due = fields.Date(
        string='วันที่ครบกำหนด (Due Date)',
        required=True,
        tracking=True,
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='คู่ค้า (Partner)',
        required=True,
        tracking=True,
    )

    # ─── State Machine ───────────────────────────────────────────────
    state = fields.Selection(
        selection=[
            ('draft', 'ร่าง (Draft)'),
            ('holding', 'ถือเช็ค (Holding)'),
            ('cleared', 'เคลียร์แล้ว (Cleared)'),
            ('bounced', 'เช็คคืน (Bounced)'),
            ('cancelled', 'ยกเลิก (Cancelled)'),
        ],
        string='สถานะ (Status)',
        default='draft',
        required=True,
        tracking=True,
    )

    # ─── Accounting Links ────────────────────────────────────────────
    journal_id = fields.Many2one(
        'account.journal',
        string='สมุดรายวัน (Journal)',
        domain=[('type', 'in', ['bank', 'cash'])],
        help='Journal to use when creating the clearing entry',
    )
    move_id = fields.Many2one(
        'account.move',
        string='รายการบันทึกบัญชี (Journal Entry)',
        readonly=True,
        copy=False,
    )
    payment_id = fields.Many2one(
        'account.payment',
        string='การชำระเงิน (Payment)',
        readonly=True,
        copy=False,
    )
    invoice_ids = fields.Many2many(
        'account.move',
        'account_cheque_invoice_rel',
        'cheque_id',
        'invoice_id',
        string='ใบแจ้งหนี้/ใบตั้งหนี้ที่ต้องการตัดยอด (Invoices to Settle)',
        # หมายเหตุ: ไม่ใส่ domain ตรงนี้โดยตั้งใจ — Odoo ใช้ domain ของ
        # relational field ตอน "อ่าน" ค่าด้วย ไม่ใช่แค่ตอนเลือกในหน้าจอ
        # ถ้าใส่ domain กรองเฉพาะ payment_state='not_paid'/'partial' ไว้
        # ตรงนี้ พอเคลียร์เช็คแล้วใบแจ้งหนี้เปลี่ยนเป็น 'paid' รายการที่
        # เชื่อมไว้จะ "หายไปจากที่แสดง" ทั้งที่ยังจับคู่กันถูกต้องจริง —
        # การกรองตอนเลือก (เฉพาะใบที่ยังไม่จ่าย) ทำผ่าน onchange ด้านล่าง
        # แทน ซึ่งเป็น dynamic domain ที่กรองแค่ตอนเลือก ไม่กระทบตอนอ่าน
        help='เลือกใบแจ้งหนี้ (เช็ครับ) หรือใบตั้งหนี้ (เช็คจ่าย) ที่เช็คใบนี้ใช้ชำระ '
             'เมื่อเคลียร์เช็ค ระบบจะจับคู่ (reconcile) ยอดให้อัตโนมัติ ไม่ต้องจับคู่เอง '
             'ในภายหลัง — ถ้าไม่เลือกไว้ จะสร้างแค่รายการบัญชีลอย ๆ เหมือนเดิม',
    )
    company_id = fields.Many2one(
        'res.company',
        string='บริษัท (Company)',
        default=lambda self: self.env.company,
        required=True,
    )
    date = fields.Date(
        string='วันที่ (สำหรับรายงาน)',
        related='date_issue',
        readonly=True,
        help='ใช้เป็นชื่อฟิลด์เดียวกับ account.payment เพื่อให้เทมเพลตรายงาน '
             'หนังสือรับรองหัก ณ ที่จ่าย (50 ทวิ) ใช้ร่วมกันได้ทั้งสองโมเดล',
    )
    note = fields.Text(
        string='หมายเหตุ (Notes)',
    )

    # ─── Withholding Tax (เฉพาะเช็คจ่าย) ──────────────────────────────
    # หมายเหตุ: เช็คจ่าย (outbound) มักต้องหัก ณ ที่จ่ายเหมือนจ่ายด้วยเงินสด/
    # โอน แต่ก่อนหน้านี้ระบบรองรับ WHT เฉพาะ account.payment เท่านั้น
    # เช็คจ่ายจึงต้องบันทึกยอดเต็มเสมอ — เพิ่มฟิลด์ชุดเดียวกับฝั่ง
    # account.payment ให้ที่นี่ด้วย เพื่อให้หักภาษี ณ ที่จ่ายตอนเคลียร์เช็คได้
    wht_tax_id = fields.Many2one(
        'account.tax',
        string='อัตราภาษีหัก ณ ที่จ่าย (WHT Rate)',
        domain=[('type_tax_use', '=', 'purchase')],
    )
    wht_base_amount = fields.Monetary(
        string='ฐานภาษี (WHT Base)',
        currency_field='currency_id',
        help='ยอดที่ใช้คำนวณภาษีหัก ณ ที่จ่าย — ต้องเป็นยอด "ก่อนภาษีมูลค่าเพิ่ม" เสมอ',
    )
    wht_amount = fields.Monetary(
        string='จำนวนภาษีหัก ณ ที่จ่าย (WHT Amount)',
        currency_field='currency_id',
        compute='_compute_wht_amount',
        store=True,
        readonly=False,
    )
    wht_reference = fields.Char(
        string='เลขที่หนังสือรับรอง (WHT Cert. No.)',
        copy=False,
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
    )
    wht_pnd_type = fields.Selection(
        selection=[
            ('pnd1', 'ภ.ง.ด. 1'),
            ('pnd3', 'ภ.ง.ด. 3'),
            ('pnd53', 'ภ.ง.ด. 53'),
        ],
        string='แบบยื่น (PND Type)',
    )

    @api.depends('wht_tax_id', 'wht_base_amount')
    def _compute_wht_amount(self):
        for rec in self:
            if rec.wht_tax_id and rec.wht_base_amount:
                rec.wht_amount = abs(rec.wht_base_amount * rec.wht_tax_id.amount / 100.0)
            else:
                rec.wht_amount = 0.0

    # ─── SQL Constraints ─────────────────────────────────────────────
    _sql_constraints = [
        (
            'amount_positive',
            'CHECK(amount > 0)',
            'จำนวนเงินต้องมากกว่า 0 (Amount must be positive)!'
        ),
    ]

    # ─── Onchange ────────────────────────────────────────────────────
    @api.onchange('partner_id', 'cheque_type')
    def _onchange_partner_or_type_clear_invoices(self):
        """เปลี่ยนคู่ค้าหรือประเภทเช็ค → ล้างรายการใบแจ้งหนี้เดิม และกรอง
        ให้เหลือเฉพาะใบที่ตรงกับคู่ค้า/ประเภทที่เลือกใหม่ ป้องกันเลือกข้ามคู่ค้า
        หรือเลือกใบขายมาผูกกับเช็คจ่าย (ผิดฝั่งบัญชี)"""
        self.invoice_ids = [(5, 0, 0)]
        move_types = ['out_invoice', 'out_refund'] if self.cheque_type == 'inbound' else ['in_invoice', 'in_refund']
        domain = [
            ('move_type', 'in', move_types),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial')),
        ]
        if self.partner_id:
            domain.append(('partner_id', '=', self.partner_id.id))
        return {'domain': {'invoice_ids': domain}}

    @api.onchange('invoice_ids')
    def _onchange_invoice_ids_set_amount(self):
        """เติม "จำนวนเงิน" ให้อัตโนมัติจากยอดคงเหลือของใบแจ้งหนี้/ใบตั้งหนี้
        ที่เลือกไว้ — ใช้ amount_residual_signed ซึ่ง Odoo แปลงเป็นสกุลเงิน
        บริษัท (THB) ให้ถูกต้องอยู่แล้วเสมอ แม้ใบนั้นจะออกเป็นสกุลเงิน
        ต่างประเทศก็ตาม (เช็คของธนาคารไทยเป็น THB เสมอ ไม่ใช่สกุลเงิน
        เดียวกับใบแจ้งหนี้) ผู้ใช้ยังแก้ตัวเลขเองภายหลังได้ตามปกติ
        """
        if self.invoice_ids:
            total = sum(abs(inv.amount_residual_signed) for inv in self.invoice_ids)
            if total:
                self.amount = total
                self.currency_id = self.env.company.currency_id

    # ─── State Transition Actions ────────────────────────────────────
    def action_receive(self):
        """Draft → Holding: Receive or issue the cheque."""
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('สามารถรับเช็คได้เฉพาะสถานะร่างเท่านั้น'))
            rec.state = 'holding'

    def action_clear(self):
        """Holding → Cleared: Clear the cheque and create journal entry."""
        for rec in self:
            if rec.state != 'holding':
                raise UserError(_('สามารถเคลียร์เช็คได้เฉพาะสถานะถือเช็คเท่านั้น'))
            if not rec.journal_id:
                raise UserError(_(
                    'กรุณาระบุสมุดรายวัน (Journal) ก่อนเคลียร์เช็ค'
                ))
            rec._create_clearing_entry()
            rec.state = 'cleared'

    def action_bounce(self):
        """Holding → Bounced: Mark cheque as bounced."""
        for rec in self:
            if rec.state != 'holding':
                raise UserError(_('สามารถทำเช็คคืนได้เฉพาะสถานะถือเช็คเท่านั้น'))
            rec.state = 'bounced'

    def action_cancel(self):
        """Any state → Cancelled: Cancel the cheque and reverse entry if exists."""
        for rec in self:
            if rec.move_id and rec.move_id.state == 'posted':
                rec.move_id._reverse_moves(
                    default_values_list=[{
                        'ref': _('ยกเลิกเช็ค: %s') % rec.name,
                    }],
                    cancel=True,
                )
            rec.state = 'cancelled'

    def action_reset_to_draft(self):
        """Cancelled/Bounced → Draft: Reset cheque to draft."""
        for rec in self:
            if rec.state not in ('cancelled', 'bounced'):
                raise UserError(_('สามารถรีเซ็ตได้เฉพาะสถานะยกเลิกหรือเช็คคืน'))
            rec.state = 'draft'

    # ─── Journal Entry Creation ──────────────────────────────────────
    def _create_clearing_entry(self):
        """Create a journal entry when cheque clears."""
        self.ensure_one()
        AccountMove = self.env['account.move']

        # ── หาบัญชีลูกหนี้/เจ้าหนี้ที่จะตัดยอดจริง ──
        # หมายเหตุ: เดิมเดายึดตามทิศทางเช็คเสมอ (เช็คจ่าย → บัญชีเจ้าหนี้,
        # เช็ครับ → บัญชีลูกหนี้) ซึ่ง "ผิด" ในกรณีเช็คจ่ายคืนเงินให้ลูกค้า
        # (เช่น คืนเงินค่าสินค้า) เพราะต้องตัดบัญชีลูกหนี้ ไม่ใช่เจ้าหนี้ —
        # ถ้าผูกใบแจ้งหนี้/ใบตั้งหนี้ไว้ (invoice_ids) ให้ยึดตามบัญชีที่
        # เปิดค้างอยู่จริงในเอกสารนั้นแทนการเดาจากทิศทางเช็ค
        invoice_ar_ap_account = False
        if self.invoice_ids:
            open_lines = self.invoice_ids.line_ids.filtered(
                lambda l: l.account_id.account_type in ('asset_receivable', 'liability_payable')
                and not l.reconciled
            )
            invoice_ar_ap_account = open_lines[:1].account_id

        if self.cheque_type == 'inbound':
            # Debit: Bank, Credit: Cheque Receivable (use journal default accounts)
            debit_account = self.journal_id.default_account_id
            credit_account = invoice_ar_ap_account or (
                self.partner_id.property_account_receivable_id
                or self.company_id.account_journal_payment_debit_account_id
            )
            ar_ap_account = credit_account
            label = _('เคลียร์เช็ครับ: %s') % self.name
        else:
            # Debit: Cheque Payable, Credit: Bank
            debit_account = invoice_ar_ap_account or (
                self.partner_id.property_account_payable_id
                or self.company_id.account_journal_payment_credit_account_id
            )
            credit_account = self.journal_id.default_account_id
            ar_ap_account = debit_account
            label = _('เคลียร์เช็คจ่าย: %s') % self.name

        if not debit_account or not credit_account:
            raise UserError(_(
                'ไม่พบบัญชีสำหรับบันทึกรายการ กรุณาตรวจสอบการตั้งค่าสมุดรายวันและคู่ค้า'
            ))

        # ── หัก ณ ที่จ่าย (เฉพาะเช็คจ่าย) ──
        # บรรทัดเจ้าหนี้ (debit_account/ar_ap_account) ต้องคงยอดเต็มไว้เสมอ
        # เพื่อให้จับคู่ (reconcile) กับใบตั้งหนี้ยอดเต็มได้ — หักเฉพาะฝั่ง
        # ธนาคาร (credit_account) ลง แล้วเพิ่มบรรทัดใหม่เข้าบัญชีภาษี
        # หัก ณ ที่จ่ายค้างจ่ายแทน (แยกตามอัตราภาษี เหมือนฝั่ง account.payment)
        wht_amount = 0.0
        wht_account = False
        if self.cheque_type == 'outbound' and self.wht_amount and not self.currency_id.is_zero(self.wht_amount):
            if not self.wht_tax_id or not self.wht_tax_id.wht_payable_account_id:
                raise UserError(_(
                    'กรุณาตั้งค่า "บัญชีภาษีหัก ณ ที่จ่ายค้างจ่าย" ให้กับอัตราภาษี "%s" ก่อน\n'
                    'ไปที่ การตั้งค่า > บัญชี > ภาษี เลือกอัตรานี้ แล้วระบุบัญชีในช่อง '
                    '"บัญชีภาษีหัก ณ ที่จ่ายค้างจ่าย"'
                ) % (self.wht_tax_id.name or ''))
            wht_amount = self.wht_amount
            wht_account = self.wht_tax_id.wht_payable_account_id

        credit_line_amount = self.amount - wht_amount

        line_vals = [
            (0, 0, {
                'name': label,
                'account_id': debit_account.id,
                'partner_id': self.partner_id.id,
                'debit': self.amount,
                'credit': 0.0,
            }),
            (0, 0, {
                'name': label,
                'account_id': credit_account.id,
                'partner_id': self.partner_id.id,
                'debit': 0.0,
                'credit': credit_line_amount,
            }),
        ]
        if wht_amount:
            line_vals.append((0, 0, {
                'name': _('ภาษีหัก ณ ที่จ่าย: %s') % (self.wht_tax_id.name or ''),
                'account_id': wht_account.id,
                'partner_id': self.partner_id.id,
                'debit': 0.0,
                'credit': wht_amount,
            }))

        move_vals = {
            'journal_id': self.journal_id.id,
            'date': fields.Date.context_today(self),
            'ref': label,
            'line_ids': line_vals,
        }

        move = AccountMove.create(move_vals)
        move.action_post()
        self.move_id = move.id

        # ── ตัดยอดอัตโนมัติกับใบแจ้งหนี้/ใบตั้งหนี้ที่เลือกไว้ ──
        # (ถ้าไม่ได้เลือกไว้ ก็ข้ามส่วนนี้ไป เหมือนพฤติกรรมเดิม)
        if self.invoice_ids:
            clearing_line = move.line_ids.filtered(lambda l: l.account_id == ar_ap_account)
            open_invoice_lines = self.invoice_ids.line_ids.filtered(
                lambda l: l.account_id == ar_ap_account and not l.reconciled
            )
            lines_to_reconcile = clearing_line + open_invoice_lines
            if len(lines_to_reconcile) > 1:
                lines_to_reconcile.reconcile()

    # ─── Smart Button Action ─────────────────────────────────────────
    def action_view_journal_entry(self):
        """Open the linked journal entry from the stat button."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('รายการบันทึกบัญชี'),
            'res_model': 'account.move',
            'res_id': self.move_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

