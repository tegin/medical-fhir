/** @odoo-module **/

import {_lt} from "@web/core/l10n/translation";
import {registry} from "@web/core/registry";

registry.category("medical_fhir_buttons").add("medical_diagnostic_report", {
    id: 1,
    sequence: 1,
    description: _lt("Report"),
    class: "btn-medical-diagnostic-report",
    icon: "fa-file-medical-alt",
    action: "medical_diagnostic_report.medical_patient_create_diagnostic_report_act_window",
});
