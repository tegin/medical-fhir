# Copyright 2022 Creu Blanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class MedicalProcedureExternalRequest(models.Model):
    _name = "medical.procedure.external.request"
    _inherit = ["medical.event", "digest.base"]
    _description = "Procedure external"
    _rec_name = "internal_identifier"

    @api.model
    def _get_states(self):
        return {
            "draft": ("Draft", "draft"),
            "final": ("Final", "done"),
            "cancelled": ("Cancelled", "done"),
        }

    name = fields.Char(
        string="Procedure Name",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    fhir_state = fields.Selection(
        default="draft",
    )
    lang = fields.Selection(string="Language", selection="_get_lang", readonly=True)
    patient_id = fields.Many2one(
        related="encounter_id.patient_id",
        store=True,
        required=False,
        readonly=True,
    )
    patient_name = fields.Char()
    encounter_id = fields.Many2one("medical.encounter", readonly=True)
    vat = fields.Char(string="VAT", readonly=True)
    patient_age = fields.Integer(readonly=True)
    patient_origin = fields.Char(
        readonly=True,
    )
    issued_date = fields.Datetime(
        help="Date of report's publication",
        readonly=True,
        copy=False,
    )
    issued_user_id = fields.Many2one(
        "res.users", string="Issued by User", readonly=True, copy=False
    )
    composition = fields.Html(readonly=True)
    is_cancellable = fields.Boolean(compute="_compute_is_cancellable")
    cancel_date = fields.Datetime(string="Cancelled Date", readonly=True, copy=False)
    cancel_user_id = fields.Many2one(
        "res.users", string="Cancelled by User", readonly=True, copy=False
    )
    template_ids = fields.Many2many(
        "medical.procedure.external.request.template",
        relation="medical_procedure_external_request_templates_rel",
    )

    @api.model
    def _get_lang(self):
        return self.env["res.lang"].get_installed()

    def _get_internal_identifier(self, vals):
        return (
            self.env["ir.sequence"].next_by_code("medical.procedure.external.request")
            or "/"
        )

    def draft2final_change_state(self):
        return {
            "fhir_state": "final",
            "issued_date": fields.Datetime.now(),
            "issued_user_id": self.env.user.id,
        }

    def draft2final_action(self):
        self.ensure_one()
        self.write(self.draft2final_change_state())
        # The document is signed when issued.
        self._sign_document()

    def _cancel_vals(self):
        return {
            "fhir_state": "cancelled",
            "cancel_date": fields.Datetime.now(),
            "cancel_user_id": self.env.user.id,
        }

    def cancel_action(self):
        self.write(self._cancel_vals())

    @api.depends("fhir_state")
    def _compute_is_cancellable(self):
        for rec in self:
            rec.is_cancellable = rec._is_cancellable()

    def _is_cancellable(self):
        return self.fhir_state in ("draft", "final")

    def download_report(self):
        self.ensure_one()
        return self.env.ref(
            "medical_procedure_external.medical_procedure_external"
        ).report_action(self)

    def open_document(self):
        self.ensure_one()
        url = (
            "/report/pdf/medical_procedure_external."
            + f"medical_procedure_external_request_template/{self.id}"
        )
        return {
            "isPdf": True,
            "isImage": False,
            "isText": False,
            "isVideo": False,
            "url": f"/web/static/lib/pdfjs/web/viewer.html?file={url}#pagemode=none",
            "isViewable": True,
            "defaultSource": url,
        }
