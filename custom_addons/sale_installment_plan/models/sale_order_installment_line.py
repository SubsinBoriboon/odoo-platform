# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SaleOrderInstallmentLine(models.Model):
    """บรรทัดแผนแบ่งงวดการชำระเงิน ผูกกับใบสั่งขาย 1 ใบ

    แต่ละงวดเมื่อกด "ออกใบแจ้งหนี้งวดนี้" จะเรียกใช้กลไก "เงินดาวน์ (%)"
    มาตรฐานของ Odoo (sale.advance.payment.inv) ให้เอง ตามเปอร์เซ็นต์ที่
    ตั้งไว้ในงวดนั้น แล้วผูกใบแจ้งหนี้ที่สร้างได้กลับมาไว้ที่บรรทัดนี้
    เพื่อให้ติดตามได้ว่างวดไหนออกใบแจ้งหนี้ไปแล้วบ้าง
    """
    _name = 'sale.order.installment.line'
    _description = 'แผนแบ่งงวดการชำระเงิน'
    _order = 'sequence, id'

    sequence = fields.Integer(string='ลำดับ', default=10)
    order_id = fields.Many2one('sale.order', string='ใบสั่งขาย', required=True, ondelete='cascade')
    name = fields.Char(string='ชื่องวด', required=True, default='งวดชำระเงิน')
    percent = fields.Float(string='% ของยอดรวม', required=True)
    amount = fields.Monetary(string='จำนวนเงิน (โดยประมาณ)', compute='_compute_amount', currency_field='currency_id')
    currency_id = fields.Many2one(related='order_id.currency_id')
    date_due = fields.Date(string='ครบกำหนด')
    state = fields.Selection(
        [('draft', 'รอออกใบแจ้งหนี้'), ('invoiced', 'ออกใบแจ้งหนี้แล้ว')],
        string='สถานะ', default='draft', copy=False,
    )
    invoice_id = fields.Many2one('account.move', string='ใบแจ้งหนี้', copy=False, readonly=True)

    @api.depends('percent', 'order_id.amount_total')
    def _compute_amount(self):
        for line in self:
            line.amount = line.order_id.amount_total * (line.percent or 0.0) / 100.0

    def action_create_invoice(self):
        self.ensure_one()
        if self.state == 'invoiced':
            raise UserError(_('งวดนี้ออกใบแจ้งหนี้ไปแล้ว'))
        if self.order_id.state != 'sale':
            raise UserError(_('ต้องยืนยันใบสั่งขายก่อนจึงจะออกใบแจ้งหนี้ได้'))
        if self.percent <= 0:
            raise UserError(_('กรุณาระบุ %% ของงวดนี้ให้มากกว่า 0'))

        wizard = self.env['sale.advance.payment.inv'].create({
            'advance_payment_method': 'percentage',
            'sale_order_ids': [(6, 0, [self.order_id.id])],
            'amount': self.percent,
        })
        invoices = wizard._create_invoices(wizard.sale_order_ids)
        self.write({'state': 'invoiced', 'invoice_id': invoices[:1].id})

        return {
            'type': 'ir.actions.act_window',
            'name': _('ใบแจ้งหนี้งวด: %s') % self.name,
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': invoices[0].id,
        }

    def action_view_invoice(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('ใบแจ้งหนี้งวด: %s') % self.name,
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.invoice_id.id,
        }
