# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import ast

from odoo.tests import TransactionCase


class TestMedicalPatient(TransactionCase):
    def setUp(self):
        super(TestMedicalPatient, self).setUp()
        self.patient_1 = self.env["medical.patient"].create(
            {"name": "Patient 1", "vat": "47238567H"}
        )
        self.encounter_1 = self.env["medical.encounter"].create(
            {"name": "Encounter 1", "patient_id": self.patient_1.id}
        )
        self.template_1 = self.env[
            "medical.procedure.external.request.template"
        ].create(
            {
                "name": "Template 1",
                "composition": "Everything is ok",
            }
        )
        report_generation = self.env[
            "medical.encounter.create.external.request"
        ].create(
            {
                "encounter_id": self.encounter_1.id,
                "template_id": self.template_1.id,
            }
        )
        action = report_generation.generate()
        self.report = self.env[action.get("res_model")].browse(action.get("res_id"))

    def test_report_extra_buttons(self):
        button = self.env.ref(
            "medical_procedure_external."
            "medical_patient_create_procedure_external_act_window"
        )
        buttons = ast.literal_eval(self.patient_1.report_extra_buttons)
        self.assertTrue(any(b["name"] == button.id for b in buttons))

    def test_medical_report_view_actions(self):
        medical_report = self.env["medical.report"].search(
            [
                ("model", "=", "medical.procedure.external.request"),
                ("res_id", "=", self.report.id),
            ]
        )
        self.assertTrue(medical_report)
        self.assertEqual(
            medical_report.get_formview_action(),
            self.report.get_formview_action(),
        )
        self.assertEqual(medical_report.open_document(), self.report.open_document())

    def test_medical_report_download(self):
        medical_report = self.env["medical.report"].search(
            [
                ("model", "=", "medical.procedure.external.request"),
                ("res_id", "=", self.report.id),
            ]
        )
        self.assertTrue(medical_report.has_download_report)
        self.assertEqual(
            medical_report.action_download_report(),
            self.env.ref(
                "medical_procedure_external.medical_procedure_external"
            ).report_action(self.report),
        )
        self.report.cancel_action()
        self.env.flush_all()
        self.env["medical.report"].invalidate_model()
        self.assertFalse(medical_report.has_download_report)
