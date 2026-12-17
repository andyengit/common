{
    "name": "Product Catalog - Product Tags",
    "icon": "/poweredbyandy_saas/static/description/icon.png",
    "version": "18.0.1.0.0",
    "category": "Sales",
    "sequence": 10,
    "summary": "Muestra las etiquetas del producto en el catálogo de productos",
    "author": "Andyengit,Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/l10n-venezuela",
    "license": "LGPL-3",
    "images": [],
    "depends": [
        "product",
        "sale",
    ],
    "data": [
        "views/product_catalog_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "l10n_ve_sale_product_catalog_tags/static/src/scss/product_catalog_tags.scss",
        ],
    },
    "demo": [],
    "installable": True,
    "auto_install": False,
    "application": False,
}
