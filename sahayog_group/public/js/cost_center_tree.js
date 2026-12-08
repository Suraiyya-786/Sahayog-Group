frappe.model.with_doctype("Cost Center", () => {
	const settings = frappe.treeview_settings["Cost Center"];
	if (!settings || !Array.isArray(settings.fields)) return;

	const zone_meta = frappe.get_meta("Cost Center")?.fields?.find((f) => f.fieldname === "custom_zone");
	const state_meta = frappe.get_meta("Cost Center")?.fields?.find((f) => f.fieldname === "custom_state");

	const add_field_if_missing = (field) => {
		if (!settings.fields.some((f) => f.fieldname === field.fieldname)) {
			settings.fields.push(field);
		}
	};

	add_field_if_missing({
		fieldtype: zone_meta?.fieldtype || "Select",
		fieldname: "custom_zone",
		label: __(zone_meta?.label || "Zone"),
		options: zone_meta?.options || "",
	});

	add_field_if_missing({
		fieldtype: state_meta?.fieldtype || "Data",
		fieldname: "custom_state",
		label: __(state_meta?.label || "State"),
	});
});
