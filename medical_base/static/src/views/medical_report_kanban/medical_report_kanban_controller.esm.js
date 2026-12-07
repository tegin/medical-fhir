/** @odoo-module **/

import {KanbanController} from "@web/views/kanban/kanban_controller";
import {registry} from "@web/core/registry";

export class MedicalReportKanbanController extends KanbanController {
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
MedicalReportKanbanController.reportButtons = [];
