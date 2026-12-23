# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class AccountBillingNote(models.Model):
    """Billing Note (ใบวางบิล) — groups unpaid invoices for collection."""
    _name = 'account.billing.note'
    _description = 'Billing Note (ใบวางบิล)'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'

    # ─── Fields ──────────────────────────────────────────────────────
    name = fields.Char(
        string='เลขที่ใบวางบิล (Billing No.)',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='ลูกค้า (Customer)',
        required=True,
        tracking=True,
        domain=[('customer_rank', '>', 0)],
    )
    date = fields.Date(
        string='วันที่วางบิล (Billing Date)',
        required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    expected_payment_date = fields.Date(
        string='วันที่คาดว่าจะรับชำระ (Expected Payment Date)',
        tracking=True,
    )
    invoice_ids = fields.Many2many(
        'account.move',
        'billing_note_invoice_rel',
        'billing_note_id',
        'invoice_id',
        string='ใบแจ้งหนี้ (Invoices)',
        domain=[
            ('move_type', 'in', ['out_invoice', 'out_refund']),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ['not_paid', 'partial']),
        ],
    )
    total_amount = fields.Monetary(
        string='ยอมรวม (Total Amount)',
        compute='_compute_total_amount',
        store=True,
        currency_field='currency_id',
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='สกุลเงิน (Currency)',
        default=lambda self: self.env.company.currency_id.id,
    )
    state = fields.Selection(
        selection=[
            ('draft', 'ร่าง (Draft)'),
            ('confirmed', 'ยืนยัน (Confirmed)'),
            ('done', 'เสร็จสิ้น (Done)'),
            ('cancelled', 'ยกเลิก (Cancelled)'),
        ],
        string='สถานะ (Status)',
        default='draft',
        required=True,
        tracking=True,
    )
    note = fields.Text(
        string='หมายเหตุ (Notes)',
    )
    company_id = fields.Many2one(
        'res.company',
        string='บริษัท (Company)',
        default=lambda self: self.env.company,
        required=True,
    )
    invoice_count = fields.Integer(
        string='จำนวนใบแจ้งหนี้',
        compute='_compute_total_amount',
        store=True,
    )

    # ─── Computed ────────────────────────────────────────────────────
    @api.depends('invoice_ids', 'invoice_ids.amount_residual')
    def _compute_total_amount(self):
        for rec in self:
            rec.total_amount = sum(rec.invoice_ids.mapped('amount_residual'))
            rec.invoice_count = len(rec.invoice_ids)

    # ─── CRUD ────────────────────────────────────────────────────────
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'account.billing.note'
                ) or _('New')
        return super().create(vals_list)

    # ─── Actions ─────────────────────────────────────────────────────
    def action_confirm(self):
        for rec in self:
            if not rec.invoice_ids:
                raise UserError(_('กรุณาเพิ่มใบแจ้งหนี้อย่างน้อย 1 รายการ'))
            rec.state = 'confirmed'

    def action_done(self):
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        for rec in self:
            rec.state = 'cancelled'

    def action_reset_to_draft(self):
        for rec in self:
            rec.state = 'draft'

    # ─── Onchange ────────────────────────────────────────────────────
    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        """Clear invoices when partner changes, and filter domain."""
        self.invoice_ids = [(5, 0, 0)]
        if self.partner_id:
            return {
                'domain': {
                    'invoice_ids': [
                        ('partner_id', '=', self.partner_id.id),
                        ('move_type', 'in', ['out_invoice', 'out_refund']),
                        ('state', '=', 'posted'),
                        ('payment_state', 'in', ['not_paid', 'partial']),
                    ]
                }
            }
