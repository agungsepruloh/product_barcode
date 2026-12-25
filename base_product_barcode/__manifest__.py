# -*- coding: utf-8 -*-
{
    'name': "Base Product Barcode",

    'summary': """
        Base module for product barcode and barcode scanner.
    """,

    'description': """
        Base module for product barcode and barcode scanner.
    """,

    'author': "Agung Sepruloh",
    'website': "https://github.com/agungsepruloh",
    'license': 'AGPL-3',
    'maintainers': ['agungsepruloh'],

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/14.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Customizations',
    'version': '18.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base', 'product'],

    # always loaded
    'data': [],

    # only loaded in demonstration mode
    'demo': [
        'demo/base_product_barcode_demo.xml',
    ],
    'images': ['static/description/banner.gif'],
}
