# -*- coding: utf-8 -*-
"""Smoke test: the module's models, added fields and data records must exist.

Generated because this module shipped no tests; it pins the registry contract that views,
ACLs and other modules depend on. A missing xmlid here means a view or menu silently does
not load.
"""
from odoo.tests.common import TransactionCase
from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestBaseProductBarcodeSmoke(TransactionCase):

    def test_models_are_registered(self):
        for model in ['base.order.line']:
            self.assertIn(model, self.env, "model %s is declared but not in the registry" % model)

    def test_added_fields_exist(self):
        for model, field in []:
            self.assertIn(
                field,
                self.env[model]._fields,
                "%s.%s is declared but missing from the registry" % (model, field),
            )

    def test_records_exist(self):
        for xmlid in []:
            self.assertTrue(self.env.ref(xmlid, raise_if_not_found=False), "missing record %s" % xmlid)
