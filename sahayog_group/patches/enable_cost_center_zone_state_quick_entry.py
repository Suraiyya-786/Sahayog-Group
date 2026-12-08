import frappe


def execute():
	frappe.make_property_setter(
		{
			"doctype": "Cost Center",
			"property": "quick_entry",
			"value": "1",
			"property_type": "Check",
		},
		is_system_generated=False,
	)

	for fieldname in ("custom_zone", "custom_state"):
		cf_name = f"Cost Center-{fieldname}"
		if frappe.db.exists("Custom Field", cf_name):
			frappe.db.set_value("Custom Field", cf_name, "allow_in_quick_entry", 1)

	frappe.clear_cache(doctype="Cost Center")
