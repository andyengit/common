import re

from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    dispatch_partner_id = fields.Many2one(
        comodel_name="res.partner",
        string="Contacto de despacho",
        compute="_compute_dispatch_address",
        help="Contacto de la orden de entrega asociada a la factura.",
    )
    dispatch_address = fields.Char(
        string="Dirección de despacho",
        compute="_compute_dispatch_address",
        help="Dirección de despacho tomada de la orden de entrega asociada "
        "a la factura.",
    )

    @api.depends(
        "picking_ids",
        "picking_ids.partner_id",
        "picking_ids.picking_type_code",
        "picking_ids.move_ids.partner_id",
        "picking_ids.partner_id.street",
        "picking_ids.partner_id.street2",
        "picking_ids.partner_id.city",
        "picking_ids.partner_id.state_id",
        "picking_ids.partner_id.zip",
        "picking_ids.partner_id.country_id",
        "picking_ids.move_ids.partner_id.street",
        "picking_ids.move_ids.partner_id.street2",
        "picking_ids.move_ids.partner_id.city",
        "picking_ids.move_ids.partner_id.state_id",
        "picking_ids.move_ids.partner_id.zip",
        "picking_ids.move_ids.partner_id.country_id",
    )
    def _compute_dispatch_address(self):
        for move in self:
            pickings = move.picking_ids.filtered(
                lambda picking: picking.picking_type_code == "outgoing"
            ) or move.picking_ids
            partners = []
            for picking in pickings:
                partner = (
                    picking.partner_id
                    or picking.move_ids.mapped("partner_id")[:1]
                )
                if partner and partner not in partners:
                    partners.append(partner)

            addresses = []
            seen = set()
            for partner in partners:
                address = move._dispatch_address_inline(partner)
                normalized = re.sub(r"\s+", " ", address).strip().casefold()
                if address and normalized not in seen:
                    seen.add(normalized)
                    addresses.append(address)

            move.dispatch_partner_id = partners[0] if partners else False
            move.dispatch_address = " | ".join(addresses) or False

    @api.model
    def _dispatch_address_inline(self, partner):
        if not partner:
            return ""
        text = partner.sudo()._display_address(without_company=True)
        return re.sub(r"\n(\s|\n)*", ", ", text).strip().strip(",")
