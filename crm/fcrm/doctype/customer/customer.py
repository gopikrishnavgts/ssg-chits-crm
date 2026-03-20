# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Customer(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		aadhaar_document: DF.Attach | None
		aadhaar_number: DF.Data | None
		address_line1: DF.Data | None
		address_line2: DF.Data | None
		age: DF.Int
		alternate_number: DF.Data | None
		city: DF.Data | None
		contact: DF.Link | None
		country: DF.Link | None
		customer_name: DF.Data
		customer_since: DF.Date | None
		customer_type: DF.Literal["Individual", "Organization"]
		date_of_birth: DF.Date | None
		email: DF.Data | None
		first_name: DF.Data | None
		last_name: DF.Data | None
		middle_name: DF.Data | None
		mobile_no: DF.Data | None
		naming_series: DF.Literal["CUST-.YYYY.-"]
		organization: DF.Link | None
		pan_document: DF.Attach | None
		pan_number: DF.Data | None
		pincode: DF.Data | None
		salutation: DF.Link | None
		source_deal: DF.Link | None
		source_lead: DF.Link | None
		state: DF.Data | None
		status: DF.Literal["Active", "Inactive", "Suspended"]
	# end: auto-generated types
	pass
