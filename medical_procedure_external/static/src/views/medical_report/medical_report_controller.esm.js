/** @odoo-module **/

import {_lt} from "@web/core/l10n/translation";
import {registry} from "@web/core/registry";

registry.category("medical_fhir_buttons").add("medical_procedure_external", {
    id: 20,
    sequence: 20,
    description: _lt("Request"),
    icon: "fa-prescription",
    class: "btn-medical-procedure-external-request",
    action: "medical_procedure_external.medical_patient_create_procedure_external_act_window",
});
