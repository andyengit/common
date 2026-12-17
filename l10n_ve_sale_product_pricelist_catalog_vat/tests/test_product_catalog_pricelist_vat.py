from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestProductCatalogPricelistVat(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.tax = cls.env["account.tax"].create(
            {
                "name": "IVA Catálogo Test",
                "amount": 16.0,
                "amount_type": "percent",
                "type_tax_use": "sale",
                "company_id": cls.company.id,
            }
        )
        cls.product = cls.env["product.product"].create(
            {
                "name": "Catalog VAT Product",
                "list_price": 100.0,
                "type": "consu",
                "taxes_id": [(6, 0, [cls.tax.id])],
            }
        )
        cls.pricelist = cls.env["product.pricelist"].create(
            {
                "name": "Catalog VAT Pricelist",
                "currency_id": cls.company.currency_id.id,
                "company_id": cls.company.id,
            }
        )
        cls.order = cls.env["sale.order"].create(
            {
                "partner_id": cls.env.ref("base.res_partner_1").id,
                "company_id": cls.company.id,
            }
        )

    def _pricelist_data(self, product=None):
        product = product or self.product
        res = self.order._get_product_catalog_order_data(product)
        return next(
            item
            for item in res[product.id]["pricelists"]
            if item["id"] == self.pricelist.id
        )

    def test_catalog_shows_price_without_tax_and_with_tax(self):
        data = self._pricelist_data()
        self.assertAlmostEqual(data["price_without_tax"], 100.0)
        self.assertAlmostEqual(data["price_with_tax"], 116.0)
        self.assertAlmostEqual(data["company_currency_price_without_tax"], 100.0)
        self.assertAlmostEqual(data["company_currency_price_with_tax"], 116.0)

    def test_company_tax_included_setting_keeps_both_prices(self):
        self.company.product_catalog_price_tax_included = False
        data = self._pricelist_data()
        self.assertAlmostEqual(data["price"], 100.0)
        self.assertAlmostEqual(data["price_without_tax"], 100.0)
        self.assertAlmostEqual(data["price_with_tax"], 116.0)

        self.company.product_catalog_price_tax_included = True
        data = self._pricelist_data()
        self.assertAlmostEqual(data["price"], 116.0)
        self.assertAlmostEqual(data["price_without_tax"], 100.0)
        self.assertAlmostEqual(data["price_with_tax"], 116.0)

    def test_product_without_tax_keeps_same_price(self):
        product = self.env["product.product"].create(
            {
                "name": "Catalog VAT Exempt Product",
                "list_price": 50.0,
                "type": "consu",
            }
        )
        data = self._pricelist_data(product)
        self.assertAlmostEqual(data["price_without_tax"], 50.0)
        self.assertAlmostEqual(data["price_with_tax"], 50.0)
