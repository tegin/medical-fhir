/** @odoo-module **/

import {MedicalReportListController} from "./medical_report_list_controller.esm";
import {MedicalReportListRenderer} from "./medical_report_list_renderer.esm";
import {listView} from "@web/views/list/list_view";
import {registry} from "@web/core/registry";

export const MedicalReportListView = {
    ...listView,
    Renderer: MedicalReportListRenderer,
    Controller: MedicalReportListController,
    buttonTemplate: "medical_base.MedicalReportListView.Buttons",
};

registry.category("views").add("medical_report_tree", MedicalReportListView);
