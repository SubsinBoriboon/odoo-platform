# -*- coding: utf-8 -*-
from odoo import models, fields, api


class PurchaseOrder(models.Model):
    """เพิ่มแผนแบ่งงวดการจ่ายเงินในใบสั่งซื้อ — สมมาตรกับฝั่งขาย

    Odoo มาตรฐานฝั่งซื้อไม่มีกลไก "เงินดาวน์ %" เหมือนฝั่งขาย ฟิลด์นี้
    เพิ่มตารางแผนงวดเข้าไปในใบสั่งซื้อ ใช้ออกบิลทีละงวดตามแผนที่ตั้งไว้
    """
    _inherit = 'purchase.order'

    installment_line_ids = fields.One2many(
        'purchase.order.installment.line', 'order_id',
        string='แผนแบ่งงวดการจ่ายเงิน',
    )
    installment_percent_total = fields.Float(
        string='รวม % ของแผนงวด',
        compute='_compute_installment_percent_total',
    )

    @api.depends('installment_line_ids.percent')
    def _compute_installment_percent_total(self):
        for order in self:
            order.installment_percent_total = sum(order.installment_line_ids.mapped('percent'))

    @api.depends('state', 'order_line.qty_to_invoice',
                 'installment_line_ids.state', 'installment_line_ids.percent')
    def _get_invoiced(self):
        """ต่อยอดจากตรรกะเดิมของ Odoo — ถ้าใช้แผนแบ่งงวด (ออกบิลตามมูลค่า
        ไม่ใช่ตามจำนวนหน่วยสินค้า) Odoo มาตรฐานจะไม่มีทางรู้ว่าออกบิลครบแล้ว
        เพราะเทียบจากจำนวนหน่วย ไม่ใช่มูลค่าเงิน จึงต้องเช็คซ้ำจากแผนงวดเอง
        ว่าทุกงวดที่ตั้ง % ไว้ ออกบิลครบหมดแล้วหรือยัง แล้วปรับสถานะให้ถูกต้อง
        """
        super()._get_invoiced()
        for order in self:
            installment_lines = order.installment_line_ids.filtered(lambda l: l.percent > 0)
            if installment_lines and all(line.state == 'invoiced' for line in installment_lines):
                order.invoice_status = 'invoiced'
