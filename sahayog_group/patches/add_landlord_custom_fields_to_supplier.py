import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def execute():
	if not frappe.db.exists("Supplier Group", "Landlord"):
		frappe.get_doc({"doctype": "Supplier Group", "supplier_group_name": "Landlord"}).insert(
			ignore_permissions=True
		)

	custom_fields = [
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "salutation",
			"label": "Salutation",
			"fieldtype": "Link",
			"options": "Salutation",
			"insert_after": "supplier_name",
			"depends_on": 'eval:doc.supplier_group=="Landlord"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_payment_mode",
			"label": "Payment Mode",
			"fieldtype": "Select",
			"options": "Sahayog Savings Account\nExternal Bank - NEFT",
			"default": "Sahayog Savings Account",
			"insert_after": "default_bank_account",
			"depends_on": 'eval:doc.supplier_group=="Landlord"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sahayog_account_no",
			"label": "Sahayog Savings A/c No",
			"fieldtype": "Data",
			"length": 15,
			"insert_after": "landlord_payment_mode",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.landlord_payment_mode=="Sahayog Savings Account"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "bank_name",
			"label": "Bank Name",
			"fieldtype": "Data",
			"insert_after": "sahayog_account_no",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.landlord_payment_mode=="External Bank - NEFT"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "bank_account_no",
			"label": "Bank Account No",
			"fieldtype": "Data",
			"insert_after": "bank_name",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.landlord_payment_mode=="External Bank - NEFT"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "ifsc_code",
			"label": "IFSC Code",
			"fieldtype": "Data",
			"length": 11,
			"insert_after": "bank_account_no",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.landlord_payment_mode=="External Bank - NEFT"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "tds_applicable",
			"label": "TDS Applicable",
			"fieldtype": "Check",
			"default": "1",
			"insert_after": "tax_id",
			"depends_on": 'eval:doc.supplier_group=="Landlord"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "tds_rate",
			"label": "TDS Rate (%)",
			"fieldtype": "Percent",
			"default": "10",
			"insert_after": "tds_applicable",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.tds_applicable==1'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "gst_applicable",
			"label": "GST Applicable",
			"fieldtype": "Check",
			"default": "0",
			"insert_after": "tds_rate",
			"depends_on": 'eval:doc.supplier_group=="Landlord"'
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_gstin",
			"label": "Landlord GSTIN",
			"fieldtype": "Data",
			"length": 15,
			"insert_after": "gst_applicable",
			"depends_on": 'eval:doc.supplier_group=="Landlord" && doc.gst_applicable==1'
		}
	]
	create_custom_fields({"Supplier": custom_fields}, update=True)
