/** @odoo-module **/
import {FormCompiler} from "@web/views/form/form_compiler";

export class HisFormCompiler extends FormCompiler {
    compileSheet() {
        const sheet = super.compileSheet(...arguments);
        sheet.setAttribute("class", sheet.getAttribute("class") + " o_his_form_sheet");
        return sheet;
    }
}
