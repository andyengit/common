from odoo import models


class ProductCatalogPricelistMixin(models.AbstractModel):
    _inherit = "product.catalog.pricelist.mixin"

    def _append_product_catalog_pricelists_data(self, record, res, products, date):
        company = record.company_id or record.env.company
        partner = self._get_catalog_tax_partner(record)
        fiscal_position = self._get_catalog_fiscal_position(record, partner, company)
        pricelists = record.env["product.pricelist"].search([("active", "=", True)])
        tax_included = company.product_catalog_price_tax_included
        for pricelist in pricelists:
            prices = pricelist._get_products_price(
                products,
                quantity=1.0,
                date=date,
            )
            currency = pricelist.currency_id
            for product in products:
                price_without_tax = prices.get(product.id, 0.0)
                price_with_tax = self._get_catalog_price_with_tax(
                    product,
                    price_without_tax,
                    currency,
                    company,
                    partner,
                    fiscal_position,
                )
                company_currency_price_without_tax = currency._convert(
                    price_without_tax,
                    company.currency_id,
                    company,
                    date,
                )
                company_currency_price_with_tax = currency._convert(
                    price_with_tax,
                    company.currency_id,
                    company,
                    date,
                )
                res[product.id].setdefault("pricelists", []).append(
                    {
                        "id": pricelist.id,
                        "name": pricelist.name + f" ({currency.symbol})",
                        "price": price_with_tax
                        if tax_included
                        else price_without_tax,
                        "company_currency_price": company_currency_price_with_tax
                        if tax_included
                        else company_currency_price_without_tax,
                        "show_company_currency": pricelist.catalog_show_company_currency,
                        "currency_id": currency.id,
                        "currency_symbol": currency.symbol,
                        "company_currency_id": company.currency_id.id,
                        "company_currency_symbol": company.currency_id.symbol,
                        "price_without_tax": price_without_tax,
                        "price_with_tax": price_with_tax,
                        "company_currency_price_without_tax": company_currency_price_without_tax,
                        "company_currency_price_with_tax": company_currency_price_with_tax,
                    }
                )
        return res
