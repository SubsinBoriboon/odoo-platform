# -*- coding: utf-8 -*-
from odoo import models, fields


class ProductTemplateSpecs(models.Model):
    """Extend product.template with advanced specs for athletic footwear
    and climbing gear (Graspifier, Groundsplay, Scramkey brands)."""
    _inherit = 'product.template'

    # ─── Advanced Specs ──────────────────────────────────────────────
    material_component_details = fields.Text(
        string='รายละเอียดส่วนประกอบวัสดุ (Material Components)',
        help='Detailed material composition, e.g., rubber compounds, '
             'adhesive types, fabric layers, sole construction details.',
    )
    exact_weight_grams = fields.Float(
        string='น้ำหนัก (กรัม) (Exact Weight)',
        digits=(10, 2),
        help='Exact product weight in grams for spec sheets and labeling.',
    )
    brand_category = fields.Selection(
        selection=[
            ('graspifier', 'Graspifier'),
            ('groundsplay', 'Groundsplay'),
            ('scramkey', 'Scramkey'),
            ('other', 'Other'),
        ],
        string='แบรนด์ (Brand Category)',
        default='other',
        help='Product brand classification for the manufacturing line.',
    )
