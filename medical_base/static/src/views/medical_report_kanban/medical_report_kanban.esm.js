/** @odoo-module **/

import {MedicalReportKanbanController} from "./medical_report_kanban_controller.esm";
import {kanbanView} from "@web/views/kanban/kanban_view";
import {registry} from "@web/core/registry";

export const MedicalReportKanbanView = {
    ...kanbanView,
    Controller: MedicalReportKanbanController,
    buttonTemplate: "medical_base.MedicalReportKanbanView.Buttons",
};

registry.category("views").add("medical_report_kanban", MedicalReportKanbanView);
