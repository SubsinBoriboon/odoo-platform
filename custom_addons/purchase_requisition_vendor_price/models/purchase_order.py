# -*- coding: utf-8 -*-
from odoo import api, fields, models


class PurchaseOrder(models.Model):
    """ดึงราคาผู้จำหน่ายอัตโนมัติ ตอนสร้าง RFQ จากใบขอซื้อ (PR) / Blanket Order

    Odoo มาตรฐานตอนก๊อปปี้บรรทัดจาก PR มาสร้าง RFQ จะเอาราคาจากบรรทัด PR
    มาตรง ๆ (เป็น 0 เสมอสำหรับ PR แบบ "ไม่ต้องมีผู้ขาย") — เมธอดนี้ทำงาน
    ต่อจาก onchange เดิม โดยไล่เช็คทุกบรรทัดที่ราคายังเป็น 0 แล้วลองค้นหา
    "ราคาผู้จำหน่าย" ที่ตรงกับผู้ขาย/ปริมาณ/วันที่ของเอกสารนี้มาเติมให้
    (เหมือนพฤติกรรมตอนเพิ่มสินค้าในใบสั่งซื้อปกติด้วยมือ)
    """
    _inherit = 'purchase.order'

    @api.onchange('requisition_id')
    def _onchange_requisition_id(self):
        res = super()._onchange_requisition_id()
        self._fill_missing_prices_from_requisition()
        return res

    @api.onchange('partner_id')
    def _onchange_partner_id_fill_requisition_prices(self):
        # onchange มาตรฐานของ requisition_id จะทำงานตอนฟอร์มเปิดครั้งแรก
        # ซึ่งตอนนั้น partner_id (ผู้ขาย) อาจยังไม่ถูกเลือก — ราคาจาก
        # ราคาผู้จำหน่ายเลยยังดึงไม่ได้ พอผู้ใช้มาเลือกผู้ขายเองภายหลัง
        # จึงต้องมาลองเติมราคาให้อีกครั้งตรงนี้
        self._fill_missing_prices_from_requisition()

    def _fill_missing_prices_from_requisition(self):
        if not self.requisition_id or not self.partner_id:
            return
        order_date = self.date_order and self.date_order.date() or fields.Date.context_today(self)
        # คำนวณสกุลเงินเป้าหมายด้วยวิธีเดียวกับที่ Odoo แกนกลางใช้ตอน
        # partner_id เปลี่ยน (ดู purchase_order.py) แทนที่จะอ่านจาก
        # self.currency_id ตรง ๆ เพราะลำดับการรัน onchange ของฟิลด์
        # เดียวกันไม่แน่นอน — self.currency_id ตอนนี้อาจยังไม่ถูกอัปเดต
        target_currency = (
            self.partner_id.property_purchase_currency_id
            or self.company_id.currency_id
        )
        for line in self.order_line:
            if not line.product_id or line.price_unit:
                continue
            seller = line.product_id._select_seller(
                partner_id=self.partner_id,
                quantity=line.product_qty,
                date=order_date,
                uom_id=line.product_uom,
            )
            # ต้องเป็นราคาของผู้ขายรายนี้โดยตรงเท่านั้น — _select_seller จะ
            # เลือก "ราคาที่ถูกที่สุดของผู้ขายรายไหนก็ได้" มาให้แทนถ้าไม่มี
            # ราคาของผู้ขายรายนี้ระบุไว้ ซึ่งจะทำให้ได้ราคาผิดคนโดยไม่รู้ตัว
            if not seller or seller.partner_id.commercial_partner_id != self.partner_id.commercial_partner_id:
                continue
            price_unit = seller.price_discounted
            if seller.currency_id != target_currency:
                price_unit = seller.currency_id._convert(
                    price_unit, target_currency, self.company_id, order_date,
                )
            line.price_unit = price_unit
