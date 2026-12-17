from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestProductCatalogTags(TransactionCase):
    def test_catalog_kanban_shows_product_tags(self):
        view = self.env.ref("product.product_view_kanban_catalog")
        arch = self.env["product.product"].get_view(view.id, "kanban")["arch"]
        self.assertIn("all_product_tag_ids", arch)
        self.assertIn("o_product_catalog_tags", arch)
