{
    "name": "Product Pricelist in Catalog - VAT",
    "icon": "/poweredbyandy_saas/static/description/icon.png",
    "version": "18.0.1.0.0",
    "category": "Sales",
    "sequence": 10,
    "summary": "Muestra en el catálogo de productos el precio sin IVA y con IVA de cada lista de precios",
    "author": "Andyengit,Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/l10n-venezuela",
    "license": "LGPL-3",
    "images": [],
    "depends": [
        "l10n_ve_sale_product_pricelist_catalog",
    ],
    "data": [],
    "assets": {
        "web.assets_backend": [
            "l10n_ve_sale_product_pricelist_catalog_vat/static/src/scss/product_catalog_pricelist_vat.scss",
            "l10n_ve_sale_product_pricelist_catalog_vat/static/src/xml/product_catalog_pricelist_vat.xml",
        ],
    },
    "demo": [],
    "installable": True,
    "auto_install": False,
    "application": False,
}
