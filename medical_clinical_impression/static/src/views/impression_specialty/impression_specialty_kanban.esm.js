/** @odoo-module **/

import {ImpressionSpecialtyKanbanController} from "./impression_specialty_kanban_controller.esm";
import {kanbanView} from "@web/views/kanban/kanban_view";
import {registry} from "@web/core/registry";

export const ImpressionSpecialtyKanbanView = {
    ...kanbanView,
    Controller: ImpressionSpecialtyKanbanController,
    buttonTemplate: "medical_clinical_impression.ImpressionSpecialtyKanbanView.Buttons",
};

registry
    .category("views")
    .add("medical_clinical_impression_specialty_kanban", ImpressionSpecialtyKanbanView);
