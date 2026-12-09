import frappe


def execute():
	"""Ensure Sahayog Super Multispecialty Hospital ERPNext Company exists for non-rent compliances."""
	company_name = "Sahayog Super Multispecialty Hospital"
	if frappe.db.exists("Company", company_name) or frappe.db.exists("Company", {"abbr": "SSMH"}):
		return

	doc = frappe.get_doc(
		{
			"doctype": "Company",
			"company_name": company_name,
			"abbr": "SSMH",
			"country": "India",
			"default_currency": "INR",
			"create_chart_of_accounts_based_on": "Standard Template",
			"chart_of_accounts": "India - Chart of Accounts",
			"gst_category": "Unregistered",
			"default_gst_rate": 18.0,
			"enable_perpetual_inventory": 1,
			"valuation_method": "FIFO",
		}
	)
	doc.insert(ignore_permissions=True)
	frappe.db.commit()
