import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def execute():
	if not frappe.db.exists("Custom Field", {"dt": "DocType Layout", "fieldname": "disabled"}):
		create_custom_fields({
			"DocType Layout": [{
				"fieldname": "disabled",
				"label": "Disabled",
				"fieldtype": "Check",
				"default": 0,
				"insert_after": "document_type"
			}]
		})
