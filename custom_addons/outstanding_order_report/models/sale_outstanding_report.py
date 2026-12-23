# -*- coding: utf-8 -*-
from odoo import tools, fields, models


class SaleOutstandingReport(models.Model):
    """รายงานค้างส่ง (SO) — รายการขายที่ยังส่งสินค้าให้ลูกค้าไม่ครบตามจำนวนที่สั่ง

    ดึงจากบรรทัดใบสั่งขาย (sale.order.line) ที่ใบสั่งขายยืนยันแล้ว (state = sale)
    และจำนวนที่ส่งแล้ว (qty_delivered) ยังน้อยกว่าจำนวนที่สั่ง (product_uom_qty)
    — ไม่รวมบรรทัดหมายเหตุ/หัวข้อ (display_type)
    """
    _name = 'sale.outstanding.report'
    _description = 'รายงานค้างส่ง (SO)'
    _auto = False
    _order = 'date_order desc'

    id = fields.Id()
    order_id = fields.Many2one('sale.order', string='ใบสั่งขาย (SO)', readonly=True)
    partner_id = fields.Many2one('res.partner', string='ลูกค้า', readonly=True)
    product_id = fields.Many2one('product.product', string='สินค้า', readonly=True)
    product_uom = fields.Many2one('uom.uom', string='หน่วย', readonly=True)
    date_order = fields.Datetime(string='วันที่สั่งขาย', readonly=True)
    commitment_date = fields.Datetime(string='วันที่รับปากส่งของ', readonly=True)
    qty_ordered = fields.Float(string='จำนวนที่สั่ง', readonly=True)
    qty_delivered = fields.Float(string='จำนวนที่ส่งแล้ว', readonly=True)
    qty_outstanding = fields.Float(string='จำนวนที่ยังค้างส่ง', readonly=True)
    company_id = fields.Many2one('res.company', string='บริษัท', readonly=True)
    state = fields.Selection(
        [('sale', 'ยืนยันแล้ว'), ('done', 'ปิดแล้ว')],
        string='สถานะ', readonly=True,
    )

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    sol.id AS id,
                    sol.order_id AS order_id,
                    so.partner_id AS partner_id,
                    sol.product_id AS product_id,
                    sol.product_uom AS product_uom,
                    so.date_order AS date_order,
                    so.commitment_date AS commitment_date,
                    sol.product_uom_qty AS qty_ordered,
                    sol.qty_delivered AS qty_delivered,
                    (sol.product_uom_qty - sol.qty_delivered) AS qty_outstanding,
                    so.company_id AS company_id,
                    so.state AS state
                FROM sale_order_line sol
                JOIN sale_order so ON so.id = sol.order_id
                WHERE so.state = 'sale'
                  AND sol.display_type IS NULL
                  AND sol.product_uom_qty > sol.qty_delivered
            )
        """ % self._table)
