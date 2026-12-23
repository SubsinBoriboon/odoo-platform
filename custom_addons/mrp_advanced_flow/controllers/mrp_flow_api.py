# -*- coding: utf-8 -*-
import json
import logging

from odoo import http
from odoo.http import request, Response

_logger = logging.getLogger(__name__)


class MrpFlowApiController(http.Controller):
    """JSON API controller for external Next.js / React Flow frontend
    to interact with Odoo Manufacturing Orders.

    All endpoints require authentication (session or API key).
    Responses are JSON with standard success/error structure.
    """

    # ─── Helper ──────────────────────────────────────────────────────
    def _json_response(self, data, status=200):
        """Return a JSON response with proper content type."""
        return Response(
            json.dumps(data, default=str),
            content_type='application/json',
            status=status,
        )

    def _get_mo(self, mo_id=None, react_flow_node_id=None):
        """Look up a Manufacturing Order by ID or React Flow Node ID."""
        MrpProduction = request.env['mrp.production'].sudo()
        if mo_id:
            mo = MrpProduction.browse(int(mo_id)).exists()
        elif react_flow_node_id:
            mo = MrpProduction.search([
                ('react_flow_node_id', '=', react_flow_node_id)
            ], limit=1)
        else:
            return None
        return mo if mo else None

    # ─── GET: MO Status ──────────────────────────────────────────────
    @http.route(
        '/api/v1/mrp/production/<int:mo_id>/status',
        type='http',
        auth='user',
        methods=['GET'],
        csrf=False,
    )
    def get_mo_status(self, mo_id, **kwargs):
        """GET /api/v1/mrp/production/<mo_id>/status
        Returns the current status of a Manufacturing Order."""
        try:
            mo = self._get_mo(mo_id=mo_id)
            if not mo:
                return self._json_response(
                    {'error': 'Manufacturing Order not found'}, 404
                )
            return self._json_response(mo.api_get_status())
        except Exception as e:
            _logger.exception('API error in get_mo_status')
            return self._json_response({'error': str(e)}, 500)

    # ─── POST: Update Flow State ─────────────────────────────────────
    @http.route(
        '/api/v1/mrp/production/<int:mo_id>/flow-state',
        type='http',
        auth='user',
        methods=['POST'],
        csrf=False,
    )
    def update_flow_state(self, mo_id, **kwargs):
        """POST /api/v1/mrp/production/<mo_id>/flow-state
        Body: {"state": "in_progress", "notes": "optional"}
        Updates the external flow state of a Manufacturing Order."""
        try:
            mo = self._get_mo(mo_id=mo_id)
            if not mo:
                return self._json_response(
                    {'error': 'Manufacturing Order not found'}, 404
                )
            data = json.loads(request.httprequest.data or '{}')
            new_state = data.get('state')
            notes = data.get('notes')
            if not new_state:
                return self._json_response(
                    {'error': 'Missing required field: state'}, 400
                )
            result = mo.api_update_flow_state(new_state, notes=notes)
            return self._json_response(result)
        except Exception as e:
            _logger.exception('API error in update_flow_state')
            return self._json_response({'error': str(e)}, 500)

    # ─── POST: Update Timecycle ──────────────────────────────────────
    @http.route(
        '/api/v1/mrp/production/<int:mo_id>/timecycle',
        type='http',
        auth='user',
        methods=['POST'],
        csrf=False,
    )
    def update_timecycle(self, mo_id, **kwargs):
        """POST /api/v1/mrp/production/<mo_id>/timecycle
        Body: {"timecycle_minutes": 45.5}
        Updates the timecycle value for a Manufacturing Order."""
        try:
            mo = self._get_mo(mo_id=mo_id)
            if not mo:
                return self._json_response(
                    {'error': 'Manufacturing Order not found'}, 404
                )
            data = json.loads(request.httprequest.data or '{}')
            timecycle = data.get('timecycle_minutes')
            if timecycle is None:
                return self._json_response(
                    {'error': 'Missing required field: timecycle_minutes'}, 400
                )
            result = mo.api_update_timecycle(float(timecycle))
            return self._json_response(result)
        except Exception as e:
            _logger.exception('API error in update_timecycle')
            return self._json_response({'error': str(e)}, 500)

    # ─── GET: List MOs by React Flow Node ────────────────────────────
    @http.route(
        '/api/v1/mrp/production/by-node/<string:node_id>',
        type='http',
        auth='user',
        methods=['GET'],
        csrf=False,
    )
    def get_mo_by_node(self, node_id, **kwargs):
        """GET /api/v1/mrp/production/by-node/<node_id>
        Look up Manufacturing Orders linked to a React Flow node."""
        try:
            mos = request.env['mrp.production'].sudo().search([
                ('react_flow_node_id', '=', node_id)
            ])
            if not mos:
                return self._json_response(
                    {'error': 'No MOs found for node: %s' % node_id}, 404
                )
            result = [mo.api_get_status() for mo in mos]
            return self._json_response({'count': len(result), 'results': result})
        except Exception as e:
            _logger.exception('API error in get_mo_by_node')
            return self._json_response({'error': str(e)}, 500)

    # ─── GET: List all synced MOs ────────────────────────────────────
    @http.route(
        '/api/v1/mrp/production/synced',
        type='http',
        auth='user',
        methods=['GET'],
        csrf=False,
    )
    def list_synced_mos(self, **kwargs):
        """GET /api/v1/mrp/production/synced
        List all Manufacturing Orders with external timecycle sync enabled."""
        try:
            mos = request.env['mrp.production'].sudo().search([
                ('external_timecycle_sync', '=', True)
            ], order='id desc', limit=100)
            result = [mo.api_get_status() for mo in mos]
            return self._json_response({'count': len(result), 'results': result})
        except Exception as e:
            _logger.exception('API error in list_synced_mos')
            return self._json_response({'error': str(e)}, 500)
