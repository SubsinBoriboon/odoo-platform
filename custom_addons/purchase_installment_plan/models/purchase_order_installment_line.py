# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class PurchaseOrderInstallmentLine(models.Model):
    """บรรทัดแผนแบ่งงวดการจ่ายเงิน ผูกกับใบสั่งซื้อ 1 ใบ

    ต่างจากฝั่งขาย (ที่ยืมกลไก "เงินดาวน์" มาตรฐานของ Odoo มาใช้) ฝั่งซื้อ
    ไม่มีกลไกแบบนั้นให้ยืม — แต่ละงวดเมื่อกด "ออกบิลงวดนี้" จะสร้างใบตั้งหนี้
    (Vendor Bill) เอง โดยคัดลอกสินค้า/บัญชี/ภาษีจากบรรทัดจริงใน PO มาคำนวณ
    สัดส่วนตาม % ของงวดนั้น ไม่ต้องตั้งค่าบัญชี "เงินดาวน์" แยกต่างหาก
    """
    _name = 'purchase.order.installment.line'
    _description = 'แผนแบ่งงวดการจ่ายเงิน (ฝั่งซื้อ)'
    _order = 'sequence, id'

    sequence = fields.Integer(string='ลำดับ', default=10)
    order_id = fields.Many2one('purchase.order', string='ใบสั่งซื้อ', required=True, ondelete='cascade')
    name = fields.Char(string='ชื่องวด', required=True, default='งวดจ่ายเงิน')
    percent = fields.Float(string='% ของยอดรวม', required=True)
    amount = fields.Monetary(string='จำนวนเงิน (โดยประมาณ)', compute='_compute_amount', currency_field='currency_id')
    currency_id = fields.Many2one(related='order_id.currency_id')
    date_due = fields.Date(string='ครบกำหนด')
    state = fields.Selection(
        [('draft', 'รอออกบิล'), ('invoiced', 'ออกบิลแล้ว')],
        string='สถานะ', default='draft', copy=False,
    )
    invoice_id = fields.Many2one('account.move', string='บิล', copy=False, readonly=True)

    @api.depends('percent', 'order_id.amount_total')
    def _compute_amount(self):
        for line in self:
            line.amount = line.order_id.amount_total * (line.percent or 0.0) / 100.0

    def action_create_invoice(self):
        self.ensure_one()
        AccountMove = self.env['account.move']

        if self.state == 'invoiced':
            raise UserError(_('งวดนี้ออกบิลไปแล้ว'))
        if self.order_id.state != 'purchase':
            raise UserError(_('ต้องยืนยันใบสั่งซื้อก่อนจึงจะออกบิลได้'))
        if self.percent <= 0:
            raise UserError(_('กรุณาระบุ %% ของงวดนี้ให้มากกว่า 0'))

        po = self.order_id
        ratio = self.percent / 100.0

        invoice_line_vals = []
        for po_line in po.order_line.filtered(lambda l: not l.display_type):
            subtotal = po_line.price_subtotal * ratio
            if po.currency_id.is_zero(subtotal):
                continue
            invoice_line_vals.append((0, 0, {
                'product_id': po_line.product_id.id,
                'name': _('%(name)s — งวด: %(installment)s (%(percent)s%%)') % {
                    'name': po_line.name,
                    'installment': self.name,
                    'percent': self.percent,
                },
                'quantity': 1,
                'price_unit': subtotal,
                'tax_ids': [(6, 0, po_line.taxes_id.ids)],
                'purchase_line_id': po_line.id,
            }))

        if not invoice_line_vals:
            raise UserError(_('ไม่พบยอดที่จะออกบิลสำหรับงวดนี้ (ยอดเป็น 0)'))

        move = AccountMove.create({
            'move_type': 'in_invoice',
            'partner_id': po.partner_id.id,
            'currency_id': po.currency_id.id,
            'invoice_origin': po.name,
            'invoice_date': fields.Date.context_today(self),
            'ref': _('งวดจ่ายเงิน: %s') % self.name,
            'invoice_line_ids': invoice_line_vals,
        })
        self.write({'state': 'invoiced', 'invoice_id': move.id})

        return {
            'type': 'ir.actions.act_window',
            'name': _('บิลงวด: %s') % self.name,
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': move.id,
        }

    def action_view_invoice(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('บิลงวด: %s') % self.name,
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.invoice_id.id,
        }
