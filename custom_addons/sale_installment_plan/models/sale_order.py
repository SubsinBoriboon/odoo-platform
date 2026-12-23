# -*- coding: utf-8 -*-
from odoo import models, fields, api


class SaleOrder(models.Model):
    """เพิ่มแผนแบ่งงวดการชำระเงิน (Installment Plan) ในใบสั่งขาย

    Odoo มาตรฐานมีแค่กลไก "เงินดาวน์" ให้กดออกใบแจ้งหนี้ทีละครั้งเอง
    ไม่มีการตั้งแผนล่วงหน้าว่าจะแบ่งกี่งวด งวดละกี่ % ครบกำหนดวันไหน
    ฟิลด์นี้เพิ่มตารางแผนงวดเข้าไปในใบสั่งขาย ใช้ประกอบการออกใบแจ้งหนี้
    ทีละงวดตามแผนที่ตั้งไว้ (ไม่ได้แทนที่กลไกเงินดาวน์เดิม แค่ช่วยวางแผน
    และติดตามว่างวดไหนออกใบแจ้งหนี้ไปแล้วบ้าง)
    """
    _inherit = 'sale.order'

    installment_line_ids = fields.One2many(
        'sale.order.installment.line', 'order_id',
        string='แผนแบ่งงวดการชำระเงิน',
    )
    installment_percent_total = fields.Float(
        string='รวม % ของแผนงวด',
        compute='_compute_installment_percent_total',
    )

    @api.depends('installment_line_ids.percent')
    def _compute_installment_percent_total(self):
        for order in self:
            order.installment_percent_total = sum(order.installment_line_ids.mapped('percent'))
