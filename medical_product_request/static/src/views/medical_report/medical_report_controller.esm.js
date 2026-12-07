/** @odoo-module **/

import {_lt} from "@web/core/l10n/translation";
import {registry} from "@web/core/registry";

registry.category("medical_fhir_buttons").add("medical_product_request", {
    id: 30,
    sequence: 30,
    description: _lt("Medication"),
    icon: "fa-pills",
    class: "btn-medical-product-request",
    action: "medical_product_request.external_medical_product_request_order_new_act_window",
});
