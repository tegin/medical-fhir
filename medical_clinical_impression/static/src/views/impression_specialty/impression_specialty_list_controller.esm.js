/** @odoo-module **/

import {ListController} from "@web/views/list/list_controller";
import {useService} from "@web/core/utils/hooks";

export class ImpressionSpecialtyListController extends ListController {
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
