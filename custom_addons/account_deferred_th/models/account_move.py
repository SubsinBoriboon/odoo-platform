# -*- coding: utf-8 -*-
from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_open_deferral(self):
        self.ensure_one()
        is_rev = self.move_type in ('out_invoice', 'out_refund')
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.deferral',
            'view_mode': 'form',
            'target': 'current',
            'context': {
                'default_source_move_id': self.id,
                'default_deferral_type': 'revenue' if is_rev else 'expense',
                'default_partner_id': self.partner_id.id,
                'default_total_amount': abs(self.amount_untaxed_signed),
                'default_start_date': self.invoice_date or self.date,
            },
        }
