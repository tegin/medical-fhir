/** @odoo-module **/

import {KanbanController} from "@web/views/kanban/kanban_controller";
import {useService} from "@web/core/utils/hooks";

export class ImpressionSpecialtyKanbanController extends KanbanController {
    setup() {
        super.setup();
        this.orm = useService("orm");
        this.actionService = useService("action");
    }
    async onClickViewAllImpressions() {
        const action = await this.orm.call(
            "medical.patient",
            "action_view_clinical_impressions",
            [[this.props.context.patient_id]]
        );
        this.actionService.doAction(action);
    }
}
