// Copyright (c) 2026, Talib Sheikh and contributors
// For license information, please see license.txt

frappe.ui.form.on("Compliance", {
	setup(frm) {
		frm.set_query("branch", () => {
			return {
				query: "sahayog_group.sahayog_group.doctype.compliance.compliance.cost_center_query",
				filters: {
					is_group: 0,
				},
			};
		});
	},

	refresh(frm) {
		set_category_indicator(frm);
		load_requests_table(frm);
		calculate_period_duration_months(frm);

		const field = frm.fields_dict.landlords;
		const grid = field && field.grid;
		if (grid) {
			grid.update_docfield_property("landlord_pan", "length", 10);
			grid.update_docfield_property("sahayog_account_no", "length", 15);
		}
	},

	category(frm) {
		set_category_indicator(frm);
	},

	is_rent(frm) {
		if (frm.doc.is_rent) {
			frm.set_value("category", "Rent & Lease");
			if (!frm.doc.obligation_type) frm.set_value("obligation_type", "Agreement");
			if (!frm.doc.recurrence) frm.set_value("recurrence", "Monthly");
			if (!frm.doc.no_of_owners) frm.set_value("no_of_owners", 1);
		}
	},

	no_of_owners(frm) {
		sync_landlords_count(frm);
	},

	department(frm) {
		fill_department_head(frm);
	},

	request_tab(frm) {
		load_requests_table(frm);
	},

	monthly_rent(frm) {
		calculate_rent_increments_client(frm);
	},

	increment_type(frm) {
		calculate_rent_increments_client(frm);
	},

	increment_percentage(frm) {
		calculate_rent_increments_client(frm);
	},

	increment_amount(frm) {
		calculate_rent_increments_client(frm);
	},

	increment_frequency(frm) {
		calculate_rent_increments_client(frm);
	},

	custom_increment_months(frm) {
		calculate_rent_increments_client(frm);
	},

	start_date(frm) {
		calculate_period_duration_months(frm);
		calculate_rent_increments_client(frm);
	},

	end_date(frm) {
		calculate_period_duration_months(frm);
		calculate_rent_increments_client(frm);
	},
});

frappe.ui.form.on("Compliance Landlord Item", {
	landlords_add(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		const other_total = (frm.doc.landlords || [])
			.filter((r) => r.name !== row.name)
			.reduce((acc, r) => acc + flt(r.share_ratio), 0);
		const remaining = Math.max(0, 100 - other_total);
		frappe.model.set_value(cdt, cdn, "share_ratio", remaining);
	},

	share_ratio(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		const current_val = flt(row.share_ratio);
		const other_total = (frm.doc.landlords || [])
			.filter((r) => r.name !== row.name)
			.reduce((acc, r) => acc + flt(r.share_ratio), 0);
		const max_allowed = Math.max(0, 100 - other_total);

		if (current_val > max_allowed) {
			frappe.msgprint({
				message: __("Share ratio cannot exceed remaining limit of {0}%. Value reset to {0}%.", [max_allowed]),
				indicator: "orange",
				title: __("Share Ratio Limit Exceeded"),
			});
			frappe.model.set_value(cdt, cdn, "share_ratio", max_allowed);
		} else if (current_val < 0) {
			frappe.msgprint({
				message: __("Share ratio cannot be negative."),
				indicator: "red",
				title: __("Invalid Share Ratio"),
			});
			frappe.model.set_value(cdt, cdn, "share_ratio", 0);
		}
	},

	landlord_pan(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		const pan = String(row.landlord_pan || "").toUpperCase();
		if (pan !== (row.landlord_pan || "")) {
			frappe.model.set_value(cdt, cdn, "landlord_pan", pan);
		}
		if (pan && !/^[A-Z]{5}[0-9]{4}[A-Z]$/.test(pan)) {
			frappe.show_alert({
				message: __("Landlord PAN must be 10 characters: 5 letters, 4 digits, 1 letter (for example ABCDE1234F)."),
				indicator: "red",
			}, 7);
		}
	},

	sahayog_account_no(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		const value = String(row.sahayog_account_no || "");
		if (value && value.length !== 15) {
			frappe.show_alert({
				message: __("Sahayog Savings A/c No must be exactly 15 digits (you entered {0}).", [value.length]),
				indicator: "red",
			}, 7);
		}
	},
});

function set_category_indicator(frm) {
	if (frm.doc.category) {
		frm.page.set_indicator(frm.doc.category, "blue");
	} else {
		frm.page.clear_indicator();
	}
}

function fill_department_head(frm) {
	if (!frm.doc.department) return;
	frappe.db.get_value("Compliance Department", frm.doc.department, "department_head").then((r) => {
		const head = r && r.message && r.message.department_head;
		if (!head) return;
		frappe.db.get_value("User", head, "full_name").then((res) => {
			const fullName = (res && res.message && res.message.full_name) || head;
			const row = (frm.doc.assignments || []).find((x) => x.role === "Department Head");
			if (row) {
				frappe.model.set_value(row.doctype, row.name, "user", head);
				frappe.model.set_value(row.doctype, row.name, "name1", fullName);
			} else {
				frm.add_child("assignments", { role: "Department Head", user: head, name1: fullName });
			}
			frm.refresh_field("assignments");
		});
	});
}

function load_requests_table(frm) {
	if (!frm.fields_dict.html_filg) return;
	frappe.call({
		method: "sahayog_group.sahayog_group.doctype.compliance.compliance.get_requests_html",
		args: { compliance_name: frm.doc.name || "" },
		callback(r) {
			frm.fields_dict.html_filg.$wrapper.html((r && r.message) || "");
		},
	});
}

function sync_landlords_count(frm) {
	if (!frm.doc.is_rent) return;
	const target = parseInt(frm.doc.no_of_owners || 0, 10);
	if (target < 0) {
		frm.set_value("no_of_owners", 1);
		return;
	}
	const current = (frm.doc.landlords || []).length;
	if (current < target) {
		for (let i = current; i < target; i++) {
			frm.add_child("landlords");
		}
		frm.refresh_field("landlords");
	} else if (current > target && target > 0) {
		frappe.confirm(
			__("Decreasing No. of Owners will remove extra landlord rows. Continue?"),
			() => {
				while ((frm.doc.landlords || []).length > target) {
					frm.doc.landlords.pop();
				}
				frm.refresh_field("landlords");
			},
			() => {
				frm.set_value("no_of_owners", current);
			}
		);
	}
}

function calculate_rent_increments_client(frm) {
	if (!frm.doc.is_rent || !frm.doc.start_date || !frm.doc.end_date || !flt(frm.doc.monthly_rent)) {
		return;
	}

	const freq_map = {
		"Every 11 Months": 11,
		"Annual": 12,
		"Every 2 Years": 24,
		"Every 3 Years": 36,
		"Every 5 Years": 60,
	};

	let months_step = 12;
	if (frm.doc.increment_frequency === "Custom") {
		months_step = parseInt(frm.doc.custom_increment_months || 0, 10);
	} else {
		months_step = freq_map[frm.doc.increment_frequency] || 12;
	}

	if (months_step <= 0) {
		return;
	}

	const start_d = frappe.datetime.str_to_obj(frm.doc.start_date);
	const end_d = frappe.datetime.str_to_obj(frm.doc.end_date);

	if (start_d >= end_d) {
		return;
	}

	frm.clear_table("rent_increments");

	let current_rent = flt(frm.doc.monthly_rent);
	let cur_start = new Date(start_d.getTime());
	const inc_type = frm.doc.increment_type || "Percentage";
	const inc_pct = flt(frm.doc.increment_percentage);
	const inc_amt = flt(frm.doc.increment_amount);

	while (cur_start < end_d) {
		let next_date = new Date(cur_start.getTime());
		next_date.setMonth(next_date.getMonth() + months_step);

		let cur_end;
		if (next_date > end_d) {
			cur_end = new Date(end_d.getTime());
		} else {
			cur_end = new Date(next_date.getTime());
			cur_end.setDate(cur_end.getDate() - 1);
		}

		let inc_val = 0;
		if (cur_start > start_d) {
			if (inc_type === "Percentage") {
				inc_val = inc_pct;
				current_rent = Math.round((current_rent * (1.0 + (inc_pct / 100.0))) * 100) / 100;
			} else {
				inc_val = inc_amt;
				current_rent = Math.round((current_rent + inc_amt) * 100) / 100;
			}
		}

		let row = frm.add_child("rent_increments");
		row.effective_from = frappe.datetime.obj_to_str(cur_start);
		row.effective_to = frappe.datetime.obj_to_str(cur_end);
		row.increment_type = inc_type;
		row.increment_value = inc_val;
		row.revised_monthly_rent = current_rent;

		cur_start = next_date;
	}

	frm.refresh_field("rent_increments");
}

function calculate_period_duration_months(frm) {
	if (frm.doc.start_date && frm.doc.end_date) {
		const s = frappe.datetime.str_to_obj(frm.doc.start_date);
		const e = frappe.datetime.str_to_obj(frm.doc.end_date);
		if (e >= s) {
			const diffDays = Math.round((e - s) / (1000 * 60 * 60 * 24)) + 1;
			const months = Math.round(diffDays / 30.4375);
			frm.set_value("period_duration_months", months);
		} else {
			frm.set_value("period_duration_months", 0);
		}
	} else {
		frm.set_value("period_duration_months", 0);
	}
}
