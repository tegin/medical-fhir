/** @odoo-module **/

import {ListController} from "@web/views/list/list_controller";
import {registry} from "@web/core/registry";

export class MedicalReportListController extends ListController {
    get reportButtonsOrdered() {
        return registry
            .category("medical_fhir_buttons")
            .getAll()
            .sort((a, b) => a.sequence - b.sequence);
    }
    onClickHeaderMedicalButton(button) {
        this.actionService.doAction(button.action, {
            additionalContext: this.props.context,
        });
    }
}
