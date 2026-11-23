# Copyright 2021 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
import ast

from odoo import _, fields, models


class MedicalPatient(models.Model):

    _inherit = "medical.patient"

    def _compute_report_extra_buttons(self):
        res = super()._compute_report_extra_buttons()
        for rec in self:
            buttons = ast.literal_eval(rec.report_extra_buttons or "[]")
            buttons.append(
                {
                    "name": self.env.ref(
                        "medical_diagnostic_report."
                        "medical_patient_create_diagnostic_report_act_window"
                    ).id,
                    "type": "action",
                    "string": _("Diagnostic Report"),
                    "icon": "fa-file-medical-alt",
                    "btnClass": "btn-success",
                }
            )
            rec.report_extra_buttons = repr(buttons)
        return res

    diagnostic_report_ids = fields.One2many(
        "medical.diagnostic.report",
        inverse_name="patient_id",
        domain=[("fhir_state", "!=", "cancelled")],
    )

    def action_view_observations_with_concept(self):
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "medical_diagnostic_report."
            "medical_diagnostic_report_concepts_patient_act_window"
        )
        action["domain"] = [
            ("patient_id", "=", self.id),
            ("concept_id", "!=", False),
            ("state", "=", "final"),
        ]
        return action
