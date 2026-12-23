# -*- coding: utf-8 -*-
from odoo import fields, models, tools


class StockKitReservationReport(models.Model):
    """รายงานค้างจองสินค้าชุด (Kit Reservation Report)

    อ่านข้อมูลอย่างเดียว (SQL View) — ไม่มีการเขียน/แก้ไขข้อมูลใด ๆ
    ในตารางต้นฉบับ จึงไม่มีความเสี่ยงต่อข้อมูลบัญชี/สต๊อกที่มีอยู่

    แนวคิด: เมื่อสินค้าชุด (Kit / BoM ประเภท Phantom) ถูกแตกเป็น
    ชิ้นส่วนย่อยตอนสร้าง stock.move ระบบจะบันทึก bom_line_id ไว้ที่
    move ของชิ้นส่วนย่อยเสมอ (ดู mrp/models/stock_rule.py::run) —
    รายงานนี้จึงดึงเฉพาะ move ที่มี bom_line_id เพื่อย้อนหา
    "สินค้าชุดต้นทาง" และเทียบยอดต้องการกับยอดที่จองได้จริง
    """
    _name = 'stock.kit.reservation.report'
    _description = 'รายงานค้างจองสินค้าชุด (Kit Reservation Report)'
    _auto = False
    _order = 'component_shortage_qty desc, scheduled_date asc'

    move_id = fields.Many2one('stock.move', string='การเคลื่อนไหวสินค้า', readonly=True)
    picking_id = fields.Many2one('stock.picking', string='ใบนำส่ง/ใบรับ', readonly=True)
    origin = fields.Char(string='เอกสารต้นทาง', readonly=True)
    partner_id = fields.Many2one('res.partner', string='คู่ค้า', readonly=True)
    company_id = fields.Many2one('res.company', string='บริษัท', readonly=True)
    scheduled_date = fields.Datetime(string='วันที่กำหนดการ', readonly=True)
    state = fields.Selection(
        selection=[
            ('draft', 'ร่าง'),
            ('waiting', 'รอสินค้าอื่น'),
            ('confirmed', 'รอสินค้า'),
            ('partially_available', 'พร้อมบางส่วน'),
            ('assigned', 'พร้อม'),
            ('done', 'เสร็จสิ้น'),
            ('cancel', 'ยกเลิก'),
        ],
        string='สถานะใบนำส่ง',
        readonly=True,
    )

    # สินค้าชุด (Kit) ต้นทาง
    kit_product_id = fields.Many2one('product.product', string='สินค้าชุด (Kit)', readonly=True)
    kit_qty = fields.Float(string='จำนวนชุดที่สั่ง', readonly=True)
    bom_id = fields.Many2one('mrp.bom', string='BoM', readonly=True)

    # ชิ้นส่วนย่อยที่ขาด/พร้อม
    component_product_id = fields.Many2one('product.product', string='ชิ้นส่วนย่อย', readonly=True)
    component_demand_qty = fields.Float(string='จำนวนที่ต้องการ', readonly=True)
    component_reserved_qty = fields.Float(string='จำนวนที่จองได้', readonly=True)
    component_shortage_qty = fields.Float(string='จำนวนที่ขาด', readonly=True)
    is_short = fields.Boolean(string='ค้างจอง (ขาดของ)', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    sm.id AS id,
                    sm.id AS move_id,
                    sm.picking_id AS picking_id,
                    sm.origin AS origin,
                    sm.partner_id AS partner_id,
                    sm.company_id AS company_id,
                    sm.date AS scheduled_date,
                    sm.state AS state,

                    bom.id AS bom_id,
                    COALESCE(
                        bom.product_id,
                        (
                            SELECT pp.id FROM product_product pp
                            WHERE pp.product_tmpl_id = bom.product_tmpl_id
                            ORDER BY pp.id ASC LIMIT 1
                        )
                    ) AS kit_product_id,
                    CASE
                        WHEN bl.product_qty > 0
                        THEN (sm.product_uom_qty / bl.product_qty) * bom.product_qty
                        ELSE 0
                    END AS kit_qty,

                    sm.product_id AS component_product_id,
                    sm.product_uom_qty AS component_demand_qty,
                    sm.quantity AS component_reserved_qty,
                    GREATEST(sm.product_uom_qty - sm.quantity, 0) AS component_shortage_qty,
                    (sm.product_uom_qty - sm.quantity) > 0.0001 AS is_short

                FROM stock_move sm
                JOIN mrp_bom_line bl ON bl.id = sm.bom_line_id
                JOIN mrp_bom bom ON bom.id = bl.bom_id
                WHERE sm.bom_line_id IS NOT NULL
                  AND sm.state NOT IN ('done', 'cancel')
            )
        """ % self._table)
