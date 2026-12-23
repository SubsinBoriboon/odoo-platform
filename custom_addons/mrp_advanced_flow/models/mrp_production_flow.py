# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class MrpProductionFlow(models.Model):
    """Extend mrp.production (Manufacturing Order) with React Flow
    integration fields and external API hooks."""
    _inherit = 'mrp.production'

    # ─── React Flow Integration ──────────────────────────────────────
    react_flow_node_id = fields.Char(
        string='React Flow Node ID',
        index=True,
        copy=False,
        help='Identifier linking this MO to a node in the React Flow '
             'diagram on the external Next.js frontend.',
    )
    external_timecycle_sync = fields.Boolean(
        string='Timecycle Sync Enabled',
        default=False,
        help='When enabled, timecycle data for this MO is managed by '
             'the external Next.js frontend via API.',
    )
    external_flow_state = fields.Selection(
        selection=[
            ('idle', 'Idle'),
            ('queued', 'Queued'),
            ('in_progress', 'In Progress'),
            ('paused', 'Paused'),
            ('completed', 'Completed'),
            ('error', 'Error'),
        ],
        string='External Flow State',
        default='idle',
        tracking=True,
        help='Flow control state managed by the React Flow frontend.',
    )
    external_timecycle_minutes = fields.Float(
        string='Timecycle (minutes)',
        digits=(10, 2),
        help='Current timecycle value in minutes, synced from the '
             'external frontend system.',
    )
    external_notes = fields.Text(
        string='External System Notes',
        help='Notes or metadata from the external React Flow system.',
    )

    # ─── API Methods (callable from controllers) ─────────────────────
    def api_update_flow_state(self, new_state, notes=None):
        """Update the external flow state of this MO.
        Called by the JSON API controller from the React Flow frontend."""
        self.ensure_one()
        valid_states = dict(self._fields['external_flow_state'].selection)
        if new_state not in valid_states:
            raise UserError(_(
                'Invalid flow state: %s. Valid states: %s'
            ) % (new_state, ', '.join(valid_states.keys())))
        vals = {'external_flow_state': new_state}
        if notes:
            vals['external_notes'] = notes
        self.write(vals)
        return {
            'success': True,
            'mo_name': self.name,
            'new_state': new_state,
        }

    def api_update_timecycle(self, timecycle_minutes):
        """Update the timecycle value for this MO.
        Called by the JSON API controller from the React Flow frontend."""
        self.ensure_one()
        if not self.external_timecycle_sync:
            raise UserError(_(
                'Timecycle sync is not enabled for MO: %s'
            ) % self.name)
        self.write({
            'external_timecycle_minutes': timecycle_minutes,
        })
        return {
            'success': True,
            'mo_name': self.name,
            'timecycle_minutes': timecycle_minutes,
        }

    def api_get_status(self):
        """Return current MO status for the React Flow frontend."""
        self.ensure_one()
        return {
            'id': self.id,
            'name': self.name,
            'state': self.state,
            'react_flow_node_id': self.react_flow_node_id,
            'external_flow_state': self.external_flow_state,
            'external_timecycle_sync': self.external_timecycle_sync,
            'external_timecycle_minutes': self.external_timecycle_minutes,
            'product': self.product_id.display_name,
            'qty_producing': self.qty_producing,
            'product_qty': self.product_qty,
        }


class MrpRoutingWorkcenterFlow(models.Model):
    """Extend mrp.routing.workcenter (operations) with React Flow
    node mapping and external timecycle sync flag."""
    _inherit = 'mrp.routing.workcenter'

    react_flow_node_id = fields.Char(
        string='React Flow Node ID',
        index=True,
        copy=False,
        help='Identifier linking this operation to a node in the '
             'React Flow diagram.',
    )
    external_timecycle_sync = fields.Boolean(
        string='Timecycle Sync Enabled',
        default=False,
        help='When enabled, timecycle for this operation step is '
             'managed by the external frontend.',
    )
    external_timecycle_minutes = fields.Float(
        string='Timecycle (minutes)',
        digits=(10, 2),
        help='Timecycle value in minutes from the external system.',
    )
