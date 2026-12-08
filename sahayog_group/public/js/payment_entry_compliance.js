frappe.ui.form.on("Payment Entry", {
	refresh(frm) {
		_sync_compliance_landlord_filter(frm);
	},

	compliance(frm) {
		_sync_compliance_landlord_filter(frm, true);
		_set_compliance_landlord_amount(frm);
	},

	party_type(frm) {
		_sync_compliance_landlord_filter(frm);
	},

	party(frm) {
		_set_compliance_landlord_amount(frm);
	},

	posting_date(frm) {
		_set_compliance_landlord_amount(frm);
	},
});

function _sync_compliance_landlord_filter(frm, clear_invalid_party = false) {
	if (!frm.doc.compliance) {
		frm.set_query("party", () => ({}));
		return;
	}

	frappe.call({
		method: "sahayog_group.sahayog_group.rent_landlord_validation.get_allowed_landlords_for_compliance",
		args: { compliance: frm.doc.compliance },
		callback(r) {
			const data = r.message || {};
			const suppliers = data.suppliers || [];
			const is_rent = Boolean(data.is_rent);

			if (!is_rent && !suppliers.length) {
				frm.set_query("party", () => ({}));
				return;
			}

			if (clear_invalid_party && !frm.doc.party_type) {
				frm.set_value("party_type", "Supplier");
			}

			frm.set_query("party", () => {
				if (frm.doc.party_type === "Supplier") {
					return {
						filters: {
							name: ["in", suppliers.length ? suppliers : ["__none__"]],
						},
					};
				}
				return {};
			});

			if (
				clear_invalid_party &&
				frm.doc.party &&
				(frm.doc.party_type !== "Supplier" || !suppliers.includes(frm.doc.party))
			) {
				frappe.msgprint({
					title: __("Invalid Compliance Landlord"),
					indicator: "orange",
					message: __(
						"Selected Party {0} is not a linked landlord for Compliance {1}. Clearing Party.",
						[frm.doc.party, frm.doc.compliance]
					),
				});
				frm.set_value("party", "");
			}
		},
	});
}

function _set_compliance_landlord_amount(frm) {
	if (frm.doc.docstatus !== 0 || !frm.doc.compliance || !frm.doc.party || frm.doc.party_type !== "Supplier") {
		return;
	}

	frappe.call({
		method: "sahayog_group.sahayog_group.rent_landlord_validation.get_compliance_landlord_payment_amount",
		args: {
			compliance: frm.doc.compliance,
			party: frm.doc.party,
			posting_date: frm.doc.posting_date,
		},
		callback(r) {
			const data = r.message || {};
			if (data.has_rent && data.amount > 0) {
				frm.set_value("paid_amount", data.amount);
			}
		},
	});
}
