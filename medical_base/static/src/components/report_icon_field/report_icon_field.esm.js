/** @odoo-module **/

import {Component} from "@odoo/owl";
import {registry} from "@web/core/registry";
import {standardFieldProps} from "@web/views/fields/standard_field_props";

export class ReportIconField extends Component {}

ReportIconField.props = {
    ...standardFieldProps,
    class: String,
};

ReportIconField.extractProps = ({attrs}) => ({class: attrs.options.class || "p-1"});
ReportIconField.template = "medical_base.ReportIconField";

registry.category("fields").add("fa_icon", ReportIconField);
