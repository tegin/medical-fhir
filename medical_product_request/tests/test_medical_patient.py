# Copyright 2022 Creu Blanca

import ast

from odoo.tests.common import TransactionCase


class TestMedicalPatient(TransactionCase):
    def setUp(self):
        super(TestMedicalPatient, self).setUp()
        self.patient = self.env["medical.patient"].create({"name": "Patient"})
        self.encounter = self.env["medical.encounter"].create(
            {"patient_id": self.patient.id}
        )
        self.external_product_request_order = self.env[
            "medical.product.request.order"
        ].create(
            {
                "category": "discharge",
                "patient_id": self.patient.id,
            }
        )
        self.internal_product_request_order = self.env[
            "medical.product.request.order"
        ].create(
            {
                "category": "inpatient",
                "patient_id": self.patient.id,
            }
        )

    def test_create_medical_product_request(self):
        action = self.patient.with_context(
            **{"default_category": "discharge"}
        ).create_medical_product_request_order()
        self.assertEqual(action["res_model"], "medical.product.request.order")
        self.assertEqual(action["context"]["default_encounter_id"], self.encounter.id)
        self.assertEqual(action["context"]["default_patient_id"], self.patient.id)
        self.assertEqual(action["context"]["default_category"], "discharge")

    def test_action_view_external_medical_product_request_order_ids(self):
        self.assertEqual(self.patient.external_product_request_order_count, 1)
        action = self.patient.action_view_external_medical_product_request_order_ids()
        self.assertEqual(action["res_id"], self.external_product_request_order.id)
        self.assertEqual(action["context"]["default_patient_id"], self.patient.id)
        self.assertEqual(action["context"]["default_encounter_id"], self.encounter.id)
        self.assertEqual(action["context"]["default_category"], "discharge")

    def test_action_view_internal_medical_product_request_order_ids(self):
        self.assertEqual(self.patient.internal_product_request_order_count, 1)
        action = self.patient.action_view_internal_medical_product_request_order_ids()
        self.assertEqual(action["res_id"], self.internal_product_request_order.id)
        self.assertEqual(action["context"]["default_patient_id"], self.patient.id)
        self.assertEqual(action["context"]["default_encounter_id"], self.encounter.id)
        self.assertEqual(action["context"]["default_category"], "inpatient")

    def test_report_extra_buttons(self):
        buttons = ast.literal_eval(self.patient.report_extra_buttons)
        self.assertTrue(
            any(b["name"] == "create_medical_product_request_order" for b in buttons)
        )

    def test_medical_report_view_actions(self):
        medical_report = self.env["medical.report"].search(
            [
                ("model", "=", "medical.product.request.order"),
                ("res_id", "=", self.external_product_request_order.id),
            ]
        )
        self.assertTrue(medical_report)
        self.assertEqual(
            medical_report.get_formview_action(),
            self.external_product_request_order.get_formview_action(),
        )
        self.assertEqual(
            medical_report.open_document(),
            self.external_product_request_order.open_document(),
        )
