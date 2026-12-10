import frappe


def execute():
	"""Ensure Vehicle Compliance category exists in Compliance Category."""
	cat = "Vehicle Compliance"
	if not frappe.db.exists("Compliance Category", cat):
		doc = frappe.get_doc(
			{
				"doctype": "Compliance Category",
				"category": cat,
				"description": "Hospital vehicle registrations, RC, insurance, PUC, permit, tax receipt and speed limit compliance.",
				"is_active": 1,
			}
		)
		doc.insert(ignore_permissions=True)
		frappe.db.commit()
