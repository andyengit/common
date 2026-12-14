from odoo import Command
from odoo.tests import Form

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


class TestAccountMoveDispatchAddress(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.dispatch_partner = cls.env["res.partner"].create({
            "name": "Sucursal Despacho",
            "type": "delivery",
            "parent_id": cls.partner_a.id,
            "street": "Av. Despacho 2",
            "city": "Valencia",
        })
        cls.product_a.is_storable = True
        warehouse = cls.env["stock.warehouse"].search(
            [("company_id", "=", cls.company_data["company"].id)],
            limit=1,
        )
        cls.picking_type_out = warehouse.out_type_id

    def _create_picking(self):
        picking_form = Form(
            self.env["stock.picking"].with_context(
                default_picking_type_id=self.picking_type_out.id,
                default_partner_id=self.dispatch_partner.id,
            )
        )
        with picking_form.move_ids_without_package.new() as line_form:
            line_form.product_id = self.product_a
            line_form.product_uom_qty = 1
        return picking_form.save()

    def _create_invoice(self, pickings=None):
        line_vals = {
            "name": "Product",
            "product_id": self.product_a.id,
            "quantity": 1,
            "price_unit": 100,
            "product_uom_id": self.product_a.uom_id.id,
            "tax_ids": [Command.set(self.product_a.taxes_id.ids)],
        }
        if pickings:
            line_vals["move_line_ids"] = [
                Command.set(pickings.mapped("move_ids").ids)
            ]
        return self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": self.partner_a.id,
            "invoice_line_ids": [Command.create(line_vals)],
        })

    def test_uses_delivery_order_address(self):
        picking = self._create_picking()
        invoice = self._create_invoice(picking)
        self.assertEqual(invoice.picking_ids, picking)
        self.assertEqual(invoice.dispatch_partner_id, self.dispatch_partner)
        self.assertIn("Av. Despacho 2", invoice.dispatch_address)
        self.assertIn("Valencia", invoice.dispatch_address)

    def test_same_address_in_multiple_orders_not_repeated(self):
        pickings = self._create_picking() | self._create_picking()
        invoice = self._create_invoice(pickings)
        self.assertEqual(invoice.picking_ids, pickings)
        self.assertEqual(invoice.dispatch_address.count("Av. Despacho 2"), 1)
        self.assertNotIn("|", invoice.dispatch_address)

    def test_no_delivery_order_has_no_dispatch_address(self):
        invoice = self._create_invoice()
        self.assertFalse(invoice.picking_ids)
        self.assertFalse(invoice.dispatch_partner_id)
        self.assertFalse(invoice.dispatch_address)
