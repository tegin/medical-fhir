/** @odoo-module **/

import {ImpressionSpecialtyListController} from "./impression_specialty_list_controller.esm";
import {listView} from "@web/views/list/list_view";
import {registry} from "@web/core/registry";

export const ImpressionSpecialtyListView = {
    ...listView,
    Controller: ImpressionSpecialtyListController,
    buttonTemplate: "medical_clinical_impression.ImpressionSpecialtyListView.Buttons",
};

registry
    .category("views")
    .add("medical_clinical_impression_specialty_list", ImpressionSpecialtyListView);
