/** @odoo-module **/

import {ListRenderer} from "@web/views/list/list_renderer";

export class MedicalReportListRenderer extends ListRenderer {
    getRowClass(record) {
        var rowClass = super.getRowClass(...arguments);
        return [rowClass, record.data.css_class].join(" ");
    }
}
