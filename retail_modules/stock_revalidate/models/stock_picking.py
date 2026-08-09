from odoo import models, fields, api, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    # Allow editing date_done after validation
    date_done = fields.Datetime(readonly=False)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _get_stock_account_moves(self):
        """
        Return ALL account.move records linked to this picking.
        In Odoo 19 the link is:
            stock.move.account_move_id → account.move
        """
        self.ensure_one()
        return self.env['account.move'].search([
            ('stock_move_ids', 'in', self.move_ids.ids),
        ])

    # ------------------------------------------------------------------
    # Core helper — update all dates in-place (NO delete / recreate)
    # ------------------------------------------------------------------

    def _apply_effective_date(self, effective_date):
        """
        Push `effective_date` to every record related to this picking:
          1. stock.move.date
          2. stock.move.line.date
          3. stock_valuation_layer.create_date  (SQL — ORM field is readonly)
          4. account.move.date  (draft → change → re-post)
        """
        self.ensure_one()
        done_moves = self.move_ids.filtered(lambda m: m.state == 'done')
        if not done_moves:
            return

        # 1. Stock moves
        done_moves.write({'date': effective_date})

        # 2. Stock move lines
        done_moves.mapped('move_line_ids').write({'date': effective_date})

        # 3. SVL create_date — readonly in ORM, must use SQL
        svl = self.env['stock.valuation.layer'].search([
            ('stock_move_id', 'in', done_moves.ids),
        ])
        if svl:
            self.env.cr.execute(
                "UPDATE stock_valuation_layer SET create_date = %s WHERE id = ANY(%s)",
                (effective_date, svl.ids),
            )
            _logger.info('[%s] SVL dates updated → %s (%d records)', self.name, effective_date, len(svl))

        # 4. Account moves — reset to draft, change date, re-post
        account_moves = self._get_stock_account_moves()
        if account_moves:
            posted = account_moves.filtered(lambda m: m.state == 'posted')
            if posted:
                posted.button_draft()
            account_moves.write({'date': effective_date})
            if posted:
                posted.action_post()
            _logger.info('[%s] account.move dates updated → %s (%d records)', self.name, effective_date, len(account_moves))

        # Keep picking date_done aligned
        self.write({'date_done': effective_date})

    # ------------------------------------------------------------------
    # Override _action_done — respect pre-set date_done at validate time
    # ------------------------------------------------------------------

    def _action_done(self):
        """
        If the user set date_done BEFORE clicking Validate,
        capture it first (super() may overwrite it), then push it
        to all generated accounting entries afterward.
        """
        forced_dates = {p.id: p.date_done for p in self if p.date_done}

        res = super()._action_done()

        for picking in self:
            effective = forced_dates.get(picking.id)
            if effective:
                picking._apply_effective_date(effective)

        return res

    # ------------------------------------------------------------------
    # Re-validate button
    # ------------------------------------------------------------------

    def action_revalidate(self):
        """
        After changing date_done on a done transfer, click Re-validate
        to update all related accounting entries and SVL records in-place.
        No journal entries are deleted — they are moved to draft,
        re-dated, and re-posted.
        """
        self.ensure_one()

        if self.state != 'done':
            raise UserError(_('Only done transfers can be re-validated.'))
        if not self.date_done:
            raise UserError(_('Please set the Effective Date before re-validating.'))

        self._apply_effective_date(self.date_done)

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Re-validation Successful'),
                'message': _(
                    'Transfer %s — journal entries and valuation layers '
                    'updated to %s.'
                ) % (self.name, fields.Datetime.to_string(self.date_done)),
                'type': 'success',
                'sticky': False,
            },
        }
