# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import timedelta


class PurchaseInstallmentGenerateWizard(models.TransientModel):
    """ตัวช่วยสร้างแผนแบ่งงวดแบบเท่ากันทุกงวดอย่างรวดเร็ว (ฝั่งซื้อ)"""
    _name = 'purchase.installment.generate.wizard'
    _description = 'สร้างแผนแบ่งงวดอัตโนมัติ (ฝั่งซื้อ)'

    order_id = fields.Many2one('purchase.order', string='ใบสั่งซื้อ', required=True,
                                default=lambda self: self.env.context.get('active_id'))
    installment_count = fields.Integer(string='จำนวนงวด', default=3, required=True)
    first_due_date = fields.Date(string='ครบกำหนดงวดแรก', default=fields.Date.context_today, required=True)
    interval_days = fields.Integer(string='ห่างกันงวดละกี่วัน', default=30, required=True)

    def action_generate(self):
        self.ensure_one()
        self.order_id.installment_line_ids.filtered(lambda l: l.state == 'draft').unlink()

        count = max(self.installment_count, 1)
        base_percent = round(100.0 / count, 2)
        percents = [base_percent] * count
        percents[-1] = round(100.0 - sum(percents[:-1]), 2)

        lines_vals = []
        for i, percent in enumerate(percents):
            lines_vals.append((0, 0, {
                'sequence': (i + 1) * 10,
                'name': 'งวดที่ %d จาก %d' % (i + 1, count),
                'percent': percent,
                'date_due': self.first_due_date + timedelta(days=self.interval_days * i),
            }))
        self.order_id.write({'installment_line_ids': lines_vals})
        return {'type': 'ir.actions.act_window_close'}
