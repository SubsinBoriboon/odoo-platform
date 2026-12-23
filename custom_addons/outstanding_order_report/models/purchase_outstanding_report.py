# -*- coding: utf-8 -*-
from odoo import tools, fields, models


class PurchaseOutstandingReport(models.Model):
    """รายงานค้างรับ (PO) — รายการสั่งซื้อที่ยังได้รับสินค้าไม่ครบตามจำนวนที่สั่ง

    ดึงจากบรรทัดใบสั่งซื้อ (purchase.order.line) ที่ใบสั่งซื้อยืนยันแล้ว
    (state = purchase/done) และจำนวนที่รับแล้ว (qty_received) ยังน้อยกว่า
    จำนวนที่สั่ง (product_qty) — ไม่รวมบรรทัดหมายเหตุ/หัวข้อ (display_type)
    """
    _name = 'purchase.outstanding.report'
    _description = 'รายงานค้างรับ (PO)'
    _auto = False
    _order = 'date_order desc'

    id = fields.Id()
    order_id = fields.Many2one('purchase.order', string='ใบสั่งซื้อ (PO)', readonly=True)
    partner_id = fields.Many2one('res.partner', string='ผู้ขาย', readonly=True)
    product_id = fields.Many2one('product.product', string='สินค้า', readonly=True)
    product_uom = fields.Many2one('uom.uom', string='หน่วย', readonly=True)
    date_order = fields.Datetime(string='วันที่สั่งซื้อ', readonly=True)
    date_planned = fields.Datetime(string='วันที่คาดว่าจะได้รับ', readonly=True)
    qty_ordered = fields.Float(string='จำนวนที่สั่ง', readonly=True)
    qty_received = fields.Float(string='จำนวนที่รับแล้ว', readonly=True)
    qty_outstanding = fields.Float(string='จำนวนที่ยังค้างรับ', readonly=True)
    company_id = fields.Many2one('res.company', string='บริษัท', readonly=True)
    state = fields.Selection(
        [('purchase', 'สั่งซื้อแล้ว'), ('done', 'ปิดแล้ว')],
        string='สถานะ', readonly=True,
    )

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    pol.id AS id,
                    pol.order_id AS order_id,
                    po.partner_id AS partner_id,
                    pol.product_id AS product_id,
                    pol.product_uom AS product_uom,
                    po.date_order AS date_order,
                    pol.date_planned AS date_planned,
                    pol.product_qty AS qty_ordered,
                    pol.qty_received AS qty_received,
                    (pol.product_qty - pol.qty_received) AS qty_outstanding,
                    po.company_id AS company_id,
                    po.state AS state
                FROM purchase_order_line pol
                JOIN purchase_order po ON po.id = pol.order_id
                WHERE po.state IN ('purchase', 'done')
                  AND pol.display_type IS NULL
                  AND pol.product_qty > pol.qty_received
            )
        """ % self._table)
