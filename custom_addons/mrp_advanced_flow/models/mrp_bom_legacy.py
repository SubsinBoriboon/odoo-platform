# -*- coding: utf-8 -*-
from odoo import models, fields


class MrpBomLegacy(models.Model):
    """Extend mrp.bom with a legacy migration ID for mapping records
    from the 54-company MS Access / MySQL data import."""
    _inherit = 'mrp.bom'

    legacy_migration_id = fields.Char(
        string='Legacy Migration ID',
        index=True,
        copy=False,
        help='Unique identifier mapping this BOM to the original record '
             'in the legacy MS Access or MySQL database. Format: '
             'COMPANY_CODE-TABLE-RECORD_ID (e.g., C001-BOM-12345)',
    )


class ProductProductLegacy(models.Model):
    """Extend product.product with a legacy migration ID for mapping
    variant-level records from the 54-company data import."""
    _inherit = 'product.product'

    legacy_migration_id = fields.Char(
        string='Legacy Migration ID',
        index=True,
        copy=False,
        help='Unique identifier mapping this product variant to the '
             'original record in the legacy database.',
    )
