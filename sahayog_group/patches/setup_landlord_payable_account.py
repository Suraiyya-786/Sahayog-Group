import frappe


def execute():
	"""Create Landlord Payable account and link it to Supplier Group 'Landlord' and existing Landlord Suppliers."""
	company_name = "Sahayog Multistate Credit Co-op Society Pvt Ltd."
	if not frappe.db.exists("Company", company_name):
		return

	company_abbr = frappe.db.get_value("Company", company_name, "abbr")
	parent_account = f"Accounts Payable - {company_abbr}"
	if not frappe.db.exists("Account", parent_account):
		return

	acc_name = f"Landlord Payable - {company_abbr}"
	if not frappe.db.exists("Account", acc_name):
		acc = frappe.get_doc({
			"doctype": "Account",
			"account_name": "Landlord Payable",
			"parent_account": parent_account,
			"company": company_name,
			"account_type": "Payable",
			"is_group": 0,
		})
		acc.flags.ignore_permissions = True
		acc.insert()
		acc_name = acc.name

	if frappe.db.exists("Supplier Group", "Landlord"):
		sg_pa = frappe.db.exists("Party Account", {
			"parenttype": "Supplier Group",
			"parent": "Landlord",
			"company": company_name,
		})
		if sg_pa:
			frappe.db.set_value("Party Account", sg_pa, "account", acc_name)
		else:
			pa = frappe.get_doc({
				"doctype": "Party Account",
				"parenttype": "Supplier Group",
				"parentfield": "accounts",
				"parent": "Landlord",
				"company": company_name,
				"account": acc_name,
				"idx": 1,
			})
			pa.flags.ignore_permissions = True
			pa.insert()

	for s_name in frappe.get_all("Supplier", filters={"supplier_group": "Landlord"}, pluck="name"):
		existing = frappe.db.exists("Party Account", {
			"parenttype": "Supplier",
			"parent": s_name,
			"company": company_name,
		})
		if existing:
			frappe.db.set_value("Party Account", existing, "account", acc_name)
		else:
			pa = frappe.get_doc({
				"doctype": "Party Account",
				"parenttype": "Supplier",
				"parentfield": "accounts",
				"parent": s_name,
				"company": company_name,
				"account": acc_name,
				"idx": 1,
			})
			pa.flags.ignore_permissions = True
			pa.insert()
