from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
	create_custom_fields(
		{
			"Payment Entry": [
				{
					"fieldname": "compliance",
					"label": "Compliance",
					"fieldtype": "Link",
					"options": "Compliance",
					"insert_after": "mode_of_payment",
					"in_standard_filter": 1,
				}
			]
		},
		update=True,
	)
