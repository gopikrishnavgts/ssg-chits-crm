# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ChitGroup(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		chit_amount: DF.Currency
		description: DF.TextEditor | None
		duration_months: DF.Int
		end_date: DF.Date | None
		group_name: DF.Data
		installment_amount: DF.Currency
		start_date: DF.Date | None
		status: DF.Literal["Planned", "Active", "Completed", "Cancelled"]
		total_members: DF.Int
	# end: auto-generated types
	pass
