import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def execute():
	supplier_custom_fields = [
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_title",
			"label": "Title",
			"fieldtype": "Select",
			"options": "\nMr\nMrs\nMs",
			"insert_after": "naming_series"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "pan",
			"label": "Landlord PAN",
			"fieldtype": "Data",
			"length": 10,
			"insert_after": "gender"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sec_landlord_contact",
			"label": "Contacts",
			"fieldtype": "Section Break",
			"insert_after": "pan"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "contact_mobile",
			"label": "Mobile No",
			"fieldtype": "Data",
			"length": 10,
			"insert_after": "sec_landlord_contact"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "contact_email",
			"label": "Email ID",
			"fieldtype": "Data",
			"insert_after": "contact_mobile"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sec_landlord_address",
			"label": "Address Details",
			"fieldtype": "Section Break",
			"insert_after": "contact_email"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_address",
			"label": "Landlord Address",
			"fieldtype": "Small Text",
			"insert_after": "sec_landlord_address"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "city",
			"label": "City / Town",
			"fieldtype": "Data",
			"insert_after": "landlord_address"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "state",
			"label": "State",
			"fieldtype": "Data",
			"insert_after": "city"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "pincode",
			"label": "Postal Code / PIN",
			"fieldtype": "Data",
			"length": 6,
			"insert_after": "state"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sec_landlord_bank",
			"label": "Bank Account Details",
			"fieldtype": "Section Break",
			"insert_after": "pincode"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_payment_mode",
			"label": "Payment Mode",
			"fieldtype": "Select",
			"options": "Sahayog Savings Account\nExternal Bank - NEFT",
			"default": "Sahayog Savings Account",
			"insert_after": "sec_landlord_bank"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sahayog_account_no",
			"label": "Sahayog Savings A/c No",
			"fieldtype": "Data",
			"length": 15,
			"depends_on": 'eval:doc.landlord_payment_mode=="Sahayog Savings Account"',
			"insert_after": "landlord_payment_mode"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "bank_name",
			"label": "Bank Name",
			"fieldtype": "Data",
			"depends_on": 'eval:doc.landlord_payment_mode=="External Bank - NEFT"',
			"insert_after": "sahayog_account_no"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "bank_account_no",
			"label": "Bank Account No",
			"fieldtype": "Data",
			"depends_on": 'eval:doc.landlord_payment_mode=="External Bank - NEFT"',
			"insert_after": "bank_name"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "ifsc_code",
			"label": "IFSC Code",
			"fieldtype": "Data",
			"length": 11,
			"depends_on": 'eval:doc.landlord_payment_mode=="External Bank - NEFT"',
			"insert_after": "bank_account_no"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "sec_landlord_tax",
			"label": "",
			"fieldtype": "Section Break",
			"insert_after": "ifsc_code"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "gst_applicable",
			"label": "GST Applicable",
			"fieldtype": "Check",
			"default": "0",
			"insert_after": "sec_landlord_tax"
		},
		{
			"doctype": "Custom Field",
			"dt": "Supplier",
			"fieldname": "landlord_gstin",
			"label": "Landlord GSTIN",
			"fieldtype": "Data",
			"length": 15,
			"depends_on": "eval:doc.gst_applicable==1",
			"insert_after": "gst_applicable"
		}
	]
	create_custom_fields({"Supplier": supplier_custom_fields}, update=True)
