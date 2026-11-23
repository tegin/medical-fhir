/** @odoo-module **/

import {Component} from "@odoo/owl";
import {registry} from "@web/core/registry";

export class ReportIconField extends Component {}

ReportIconField.template = "medical_base.ReportIconField";

registry.category("fields").add("fa_icon", ReportIconField);
