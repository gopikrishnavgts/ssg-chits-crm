# Copyright (c) 2023, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.desk.form.assign_to import add as assign
from frappe.model.document import Document

from crm.fcrm.doctype.crm_service_level_agreement.utils import get_sla
from crm.fcrm.doctype.crm_status_change_log.crm_status_change_log import add_status_change_log
from crm.fcrm.doctype.fcrm_settings.fcrm_settings import get_exchange_rate


class CRMDeal(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from crm.fcrm.doctype.crm_contacts.crm_contacts import CRMContacts
		from crm.fcrm.doctype.crm_products.crm_products import CRMProducts
		from crm.fcrm.doctype.crm_rolling_response_time.crm_rolling_response_time import CRMRollingResponseTime
		from crm.fcrm.doctype.crm_status_change_log.crm_status_change_log import CRMStatusChangeLog
		from frappe.types import DF

		annual_revenue: DF.Currency
		closed_date: DF.Date | None
		communication_status: DF.Link | None
		contact: DF.Link | None
		contacts: DF.Table[CRMContacts]
		currency: DF.Link | None
		deal_owner: DF.Link | None
		deal_value: DF.Currency
		email: DF.Data | None
		exchange_rate: DF.Float
		existing_liabilities_score: DF.Int
		expected_closure_date: DF.Date | None
		expected_deal_value: DF.Currency
		first_name: DF.Data | None
		first_responded_on: DF.Datetime | None
		first_response_time: DF.Duration | None
		gender: DF.Link | None
		identity_stability_score: DF.Int
		income_stability_score: DF.Int
		industry: DF.Link | None
		job_title: DF.Data | None
		last_name: DF.Data | None
		last_responded_on: DF.Datetime | None
		last_response_time: DF.Duration | None
		lead: DF.Link | None
		lead_name: DF.Data | None
		lost_notes: DF.Text | None
		lost_reason: DF.Link | None
		mobile_no: DF.Data | None
		naming_series: DF.Literal["CRM-DEAL-.YYYY.-"]
		net_total: DF.Currency
		next_step: DF.Data | None
		no_of_employees: DF.Literal["1-10", "11-50", "51-200", "201-500", "501-1000", "1000+"]
		organization: DF.Link | None
		organization_name: DF.Data | None
		payment_capacity_score: DF.Int
		phone: DF.Data | None
		probability: DF.Percent
		products: DF.Table[CRMProducts]
		references_score: DF.Int
		response_by: DF.Datetime | None
		risk_level: DF.Literal["", "Low Risk", "Medium Risk", "High Risk"]
		rolling_responses: DF.Table[CRMRollingResponseTime]
		salutation: DF.Link | None
		sla: DF.Link | None
		sla_creation: DF.Datetime | None
		sla_status: DF.Literal["", "First Response Due", "Rolling Response Due", "Failed", "Fulfilled"]
		source: DF.Link | None
		status: DF.Link
		status_change_log: DF.Table[CRMStatusChangeLog]
		surety_strength_score: DF.Int
		territory: DF.Link | None
		total: DF.Currency
		total_risk_score: DF.Int
		website: DF.Data | None
	# end: auto-generated types

	def before_validate(self):
		self.set_sla()

	def validate(self):
		self.set_primary_contact()
		self.set_primary_email_mobile_no()
		self.calculate_risk_scores()
		self.calculate_total_risk_score()
		self.set_risk_level()
		if not self.is_new() and self.has_value_changed("deal_owner") and self.deal_owner:
			self.share_with_agent(self.deal_owner)
			self.assign_agent(self.deal_owner)
		if self.has_value_changed("status"):
			add_status_change_log(self)
			if frappe.db.get_value("CRM Deal Status", self.status, "type") == "Won":
				self.closed_date = frappe.utils.nowdate()
		self.validate_forecasting_fields()
		self.validate_lost_reason()
		self.update_exchange_rate()

	def after_insert(self):
		if self.deal_owner:
			self.assign_agent(self.deal_owner)

	def before_save(self):
		self.apply_sla()

	def set_primary_contact(self, contact=None):
		if not self.contacts:
			return

		if not contact and len(self.contacts) == 1:
			self.contacts[0].is_primary = 1
		elif contact:
			for d in self.contacts:
				if d.contact == contact:
					d.is_primary = 1
				else:
					d.is_primary = 0

	def set_primary_email_mobile_no(self):
		if not self.contacts:
			self.email = ""
			self.mobile_no = ""
			self.phone = ""
			return

		if len([contact for contact in self.contacts if contact.is_primary]) > 1:
			frappe.throw(_("Only one {0} can be set as primary.").format(frappe.bold("Contact")))

		primary_contact_exists = False
		for d in self.contacts:
			if d.is_primary == 1:
				primary_contact_exists = True
				self.email = d.email.strip() if d.email else ""
				self.mobile_no = d.mobile_no.strip() if d.mobile_no else ""
				self.phone = d.phone.strip() if d.phone else ""
				break

		if not primary_contact_exists:
			self.email = ""
			self.mobile_no = ""
			self.phone = ""

	def calculate_risk_scores(self):
		"""Auto-calculate individual risk scores based on form data"""

		# 1. Identity Stability Score (0-15)
		self.identity_stability_score = self._calculate_identity_stability()

		# 2. Income Stability Score (0-20)
		self.income_stability_score = self._calculate_income_stability()

		# 3. Payment Capacity Score (0-20)
		self.payment_capacity_score = self._calculate_payment_capacity()

		# 4. Existing Liabilities Score (0-15)
		self.existing_liabilities_score = self._calculate_existing_liabilities()

		# 5. Surety Strength Score (0-20)
		self.surety_strength_score = self._calculate_surety_strength()

		# 6. References Score (0-10)
		self.references_score = self._calculate_references()

	def _calculate_identity_stability(self):
		"""
		Calculate Identity Stability Score (0-15)
		Owned+5yrs+KYC=15 | Rented+3yrs+KYC=12 | Rented 1-3yrs=8 | Recently shifted=4 | No address=0

		Valid residence types: Owned, Rented, Parental, Company Provided, Other
		"""
		score = 0

		if not self.residence_type:
			return 0

		years = self.years_at_current_address or 0
		has_kyc = bool(self.aadhaar_number and self.pan_number)

		if self.residence_type == "Owned":
			if years >= 5 and has_kyc:
				score = 15
			elif years >= 3 and has_kyc:
				score = 12
			elif years >= 1:
				score = 10
			else:
				score = 6
		elif self.residence_type == "Rented":
			if years >= 3 and has_kyc:
				score = 12
			elif years >= 1:
				score = 8
			else:
				score = 4
		elif self.residence_type == "Parental":
			if years >= 5 and has_kyc:
				score = 14
			elif years >= 3 and has_kyc:
				score = 11
			else:
				score = 7
		elif self.residence_type == "Company Provided":
			if years >= 2 and has_kyc:
				score = 9
			elif years >= 1:
				score = 6
			else:
				score = 3
		else:
			# Other residence types
			if has_kyc and years >= 2:
				score = 6
			elif has_kyc:
				score = 4
			else:
				score = 2

		return score

	def _calculate_income_stability(self):
		"""
		Calculate Income Stability Score (0-20)
		Govt/Stable=20 | Private 3+yrs=17 | Business 5+yrs=15 | Business 2-5yrs=11 | Self-employed=6 | Unclear=0

		Valid options: Salaried, Self-Employed, Business, Professional, Retired, Homemaker, Student, Other
		"""
		if not self.occupation_type:
			return 0

		years = self.years_in_current_job or 0

		# Salaried is treated as stable income (similar to government)
		if self.occupation_type == "Salaried":
			if years >= 5:
				return 20
			elif years >= 3:
				return 17
			elif years >= 2:
				return 14
			elif years >= 1:
				return 10
			else:
				return 6
		# Professional (e.g., doctors, lawyers) - stable income
		elif self.occupation_type == "Professional":
			if years >= 5:
				return 19
			elif years >= 3:
				return 16
			elif years >= 2:
				return 13
			else:
				return 9
		# Business - requires longer track record
		elif self.occupation_type == "Business":
			if years >= 5:
				return 15
			elif years >= 2:
				return 11
			elif years >= 1:
				return 7
			else:
				return 4
		# Self-Employed - moderate stability
		elif self.occupation_type == "Self-Employed":
			if years >= 3:
				return 10
			elif years >= 1:
				return 6
			else:
				return 3
		# Retired - depends on pension
		elif self.occupation_type == "Retired":
			return 12
		# Homemaker, Student - lower scores
		elif self.occupation_type in ["Homemaker", "Student"]:
			return 2
		# Other occupation types
		else:
			if years >= 2:
				return 5
			else:
				return 2

	def _calculate_payment_capacity(self):
		"""
		Calculate Payment Capacity Score (0-20)
		Installment <15% income=20 | 15-25%=15 | 25-35%=8 | >35%=3 | No proof=0

		Valid income ranges:
		- "Below ₹1,00,000" (annual) = ~₹50,000 average
		- "₹1,00,000 - ₹3,00,000" (annual) = ~₹2,00,000 average
		- "₹3,00,000 - ₹5,00,000" (annual) = ~₹4,00,000 average
		- "₹5,00,000 - ₹10,00,000" (annual) = ~₹7,50,000 average
		- "Above ₹10,00,000" (annual) = ~₹12,00,000 average

		Note: Uses comfortable_monthly_installment (user-provided) instead of
		chit_installment_amount (auto-fetched from chit group)
		"""
		# Use comfortable_monthly_installment if available, otherwise fall back to chit_installment_amount
		installment = self.comfortable_monthly_installment or self.chit_installment_amount

		if not installment or not self.monthly_income_range:
			return 0

		# Map income range to average annual income
		income_map = {
			"Below ₹1,00,000": 50000,
			"₹1,00,000 - ₹3,00,000": 200000,
			"₹3,00,000 - ₹5,00,000": 400000,
			"₹5,00,000 - ₹10,00,000": 750000,
			"Above ₹10,00,000": 1200000
		}

		annual_income = income_map.get(self.monthly_income_range, 0)
		if annual_income == 0:
			return 0

		# Calculate installment as percentage of annual income
		installment_ratio = (installment / annual_income) * 100

		if installment_ratio < 15:
			return 20
		elif installment_ratio < 25:
			return 15
		elif installment_ratio < 35:
			return 8
		elif installment_ratio < 50:
			return 3
		else:
			return 0

	def _calculate_existing_liabilities(self):
		"""
		Calculate Existing Liabilities Score (0-15)
		No liabilities=15 | 1 EMI=12 | 2 obligations=8 | 3+ obligations=4 | Heavy debt=0
		"""
		# Count number of existing liabilities from the table (defensive check)
		liability_count = 0
		if hasattr(self, 'existing_loan_emi_details') and self.existing_loan_emi_details:
			liability_count = len(self.existing_loan_emi_details)

		if liability_count == 0:
			return 15
		elif liability_count == 1:
			return 12
		elif liability_count == 2:
			return 8
		elif liability_count == 3:
			return 4
		else:
			# 4 or more liabilities = heavy debt
			return 0

	def _calculate_surety_strength(self):
		"""
		Calculate Surety Strength Score (0-20)
		Property/FD backed=20 | Two strong guarantors=16 | One strong+moderate=12 | Weak=6 | None=0
		"""
		score = 0

		# Check for property/FD backing (defensive checks)
		has_property = bool(getattr(self, 'property_document', None))
		has_fd = bool(getattr(self, 'fixed_deposit', None))
		has_lic = bool(getattr(self, 'lic_government_bond', None))
		has_pledge = bool(getattr(self, 'chit_pledge', None))

		# Count strong guarantors (with occupation and property details)
		guarantor_count = 0

		surety_1_name = getattr(self, 'surety_1_name', None)
		surety_1_occupation = getattr(self, 'surety_1_occupation', None)
		surety_1_property = getattr(self, 'surety_1_property_details', None)

		if surety_1_name and surety_1_occupation:
			guarantor_count += 1
			if surety_1_property:
				score += 8  # Strong guarantor
			else:
				score += 4  # Moderate guarantor

		surety_2_name = getattr(self, 'surety_2_name', None)
		surety_2_occupation = getattr(self, 'surety_2_occupation', None)
		surety_2_property = getattr(self, 'surety_2_property_details', None)

		if surety_2_name and surety_2_occupation:
			guarantor_count += 1
			if surety_2_property:
				score += 8  # Strong guarantor
			else:
				score += 4  # Moderate guarantor

		# Property/FD backing gets highest score
		if has_property or has_fd or has_lic or has_pledge:
			return 20

		# Cap score at 20
		return min(score, 20) if score > 0 else 0

	def _calculate_references(self):
		"""
		Calculate References Score (0-10)
		Strong known family=10 | Good community=8 | Acceptable=5 | Unknown but no negatives=3 | Negative=0
		"""
		score = 0

		# Check if referred by someone
		has_referral = bool(self.referred_by)
		has_route = bool(self.route)
		has_reference = bool(self.reference_name and self.reference_mobile)

		if has_referral:
			# Strong known family/existing customer referral
			score = 10
		elif has_route and has_reference:
			# Good community reference with contact details
			score = 8
		elif has_reference:
			# Acceptable reference
			score = 5
		elif has_route:
			# Unknown but has some connection
			score = 3
		else:
			# No references
			score = 0

		return score

	def calculate_total_risk_score(self):
		"""Calculate total risk score from individual scores"""
		total = 0

		# Add all risk evaluation scores
		if self.identity_stability_score:
			total += self.identity_stability_score
		if self.income_stability_score:
			total += self.income_stability_score
		if self.payment_capacity_score:
			total += self.payment_capacity_score
		if self.existing_liabilities_score:
			total += self.existing_liabilities_score
		if self.surety_strength_score:
			total += self.surety_strength_score
		if self.references_score:
			total += self.references_score

		self.total_risk_score = total

	def set_risk_level(self):
		"""
		Auto-set risk level based on total score
		80-100=Low Risk | 60-79=Medium Risk | <60=High Risk
		"""
		if not self.total_risk_score:
			self.risk_level = ""
			return

		if self.total_risk_score >= 80:
			self.risk_level = "Low Risk"
		elif self.total_risk_score >= 60:
			self.risk_level = "Medium Risk"
		else:
			self.risk_level = "High Risk"

	def assign_agent(self, agent):
		if not agent:
			return

		assignees = self.get_assigned_users()
		if assignees:
			for assignee in assignees:
				if agent == assignee:
					# the agent is already set as an assignee
					return

		assign({"assign_to": [agent], "doctype": "CRM Deal", "name": self.name}, ignore_permissions=True)

	def share_with_agent(self, agent):
		if not agent:
			return

		docshares = frappe.get_all(
			"DocShare",
			filters={"share_name": self.name, "share_doctype": self.doctype},
			fields=["name", "user"],
		)

		shared_with = [d.user for d in docshares] + [agent]

		for user in shared_with:
			if user == agent and not frappe.db.exists(
				"DocShare",
				{"user": agent, "share_name": self.name, "share_doctype": self.doctype},
			):
				frappe.share.add_docshare(
					self.doctype,
					self.name,
					agent,
					write=1,
					flags={"ignore_share_permission": True},
				)
			elif user != agent:
				frappe.share.remove(self.doctype, self.name, user)

	def set_sla(self):
		"""
		Find an SLA to apply to the deal.
		"""
		if self.sla:
			return

		sla = get_sla(self)
		if not sla:
			self.first_responded_on = None
			self.first_response_time = None
			return
		self.sla = sla.name

	def apply_sla(self):
		"""
		Apply SLA if set.
		"""
		if not self.sla:
			return
		sla = frappe.get_last_doc("CRM Service Level Agreement", {"name": self.sla})
		if sla:
			sla.apply(self)

	def update_closed_date(self):
		"""
		Update the closed date based on the "Won" status.
		"""
		if self.status == "Won" and not self.closed_date:
			self.closed_date = frappe.utils.nowdate()

	def update_default_probability(self):
		"""
		Update the default probability based on the status.
		"""
		if not self.probability or self.probability == 0:
			self.probability = frappe.db.get_value("CRM Deal Status", self.status, "probability") or 0

	def update_expected_deal_value(self):
		"""
		Update the expected deal value based on the net total or total.
		"""
		if (
			frappe.db.get_single_value("FCRM Settings", "auto_update_expected_deal_value")
			and (self.net_total or self.total)
			and self.expected_deal_value
		):
			self.expected_deal_value = self.net_total or self.total

	def validate_forecasting_fields(self):
		self.update_closed_date()
		self.update_default_probability()
		self.update_expected_deal_value()
		if frappe.db.get_single_value("FCRM Settings", "enable_forecasting"):
			if not self.expected_deal_value or self.expected_deal_value == 0:
				frappe.throw(_("Expected deal value is required."), frappe.MandatoryError)
			if not self.expected_closure_date:
				frappe.throw(_("Expected closure date is required."), frappe.MandatoryError)

	def validate_lost_reason(self):
		"""
		Validate the lost reason if the status is set to "Lost".
		"""
		if self.status and frappe.get_cached_value("CRM Deal Status", self.status, "type") == "Lost":
			if not self.lost_reason:
				frappe.throw(_("Please specify a reason for losing the deal."), frappe.ValidationError)
			elif self.lost_reason == "Other" and not self.lost_notes:
				frappe.throw(_("Please specify the reason for losing the deal."), frappe.ValidationError)

	def update_exchange_rate(self):
		if self.has_value_changed("currency") or not self.exchange_rate:
			system_currency = frappe.db.get_single_value("FCRM Settings", "currency") or "USD"
			exchange_rate = 1
			if self.currency and self.currency != system_currency:
				exchange_rate = get_exchange_rate(self.currency, system_currency)

			self.db_set("exchange_rate", exchange_rate)

	@staticmethod
	def default_list_data():
		columns = [
			{
				"label": "Organization",
				"type": "Link",
				"key": "organization",
				"options": "CRM Organization",
				"width": "11rem",
			},
			{
				"label": "Annual Revenue",
				"type": "Currency",
				"key": "annual_revenue",
				"align": "right",
				"width": "9rem",
			},
			{
				"label": "Status",
				"type": "Link",
				"options": "CRM Deal Status",
				"key": "status",
				"width": "10rem",
			},
			{
				"label": "Email",
				"type": "Data",
				"key": "email",
				"width": "12rem",
			},
			{
				"label": "Mobile No.",
				"type": "Data",
				"key": "mobile_no",
				"width": "11rem",
			},
			{
				"label": "Assigned To",
				"type": "Text",
				"key": "_assign",
				"width": "10rem",
			},
			{
				"label": "Last Modified",
				"type": "Datetime",
				"key": "modified",
				"width": "8rem",
			},
		]
		rows = [
			"name",
			"organization",
			"annual_revenue",
			"status",
			"email",
			"currency",
			"mobile_no",
			"deal_owner",
			"sla_status",
			"response_by",
			"first_response_time",
			"first_responded_on",
			"modified",
			"_assign",
		]
		return {"columns": columns, "rows": rows}

	@staticmethod
	def default_kanban_settings():
		return {
			"column_field": "status",
			"title_field": "organization",
			"kanban_fields": '["annual_revenue", "email", "mobile_no", "_assign", "modified"]',
		}


@frappe.whitelist()
def add_contact(deal: str, contact: str):
	if not frappe.has_permission("CRM Deal", "write", deal):
		frappe.throw(_("Not allowed to add contact to Deal"), frappe.PermissionError)

	deal = frappe.get_cached_doc("CRM Deal", deal)
	deal.append("contacts", {"contact": contact})
	deal.save()
	return True


@frappe.whitelist()
def remove_contact(deal: str, contact: str):
	if not frappe.has_permission("CRM Deal", "write", deal):
		frappe.throw(_("Not allowed to remove contact from Deal"), frappe.PermissionError)

	deal = frappe.get_cached_doc("CRM Deal", deal)
	deal.contacts = [d for d in deal.contacts if d.contact != contact]
	deal.save()
	return True


@frappe.whitelist()
def set_primary_contact(deal: str, contact: str):
	if not frappe.has_permission("CRM Deal", "write", deal):
		frappe.throw(_("Not allowed to set primary contact for Deal"), frappe.PermissionError)

	deal = frappe.get_cached_doc("CRM Deal", deal)
	deal.set_primary_contact(contact)
	deal.save()
	return True


def create_organization(doc):
	if not doc.get("organization_name"):
		return

	existing_organization = frappe.db.exists(
		"CRM Organization", {"organization_name": doc.get("organization_name")}
	)
	if existing_organization:
		return existing_organization

	organization = frappe.new_doc("CRM Organization")
	organization.update(
		{
			"organization_name": doc.get("organization_name"),
			"website": doc.get("website"),
			"territory": doc.get("territory"),
			"industry": doc.get("industry"),
			"annual_revenue": doc.get("annual_revenue"),
		}
	)
	organization.insert(ignore_permissions=True)
	return organization.name


def contact_exists(doc):
	email_exist = frappe.db.exists("Contact Email", {"email_id": doc.get("email")})
	mobile_exist = frappe.db.exists("Contact Phone", {"phone": doc.get("mobile_no")})

	doctype = "Contact Email" if email_exist else "Contact Phone"
	name = email_exist or mobile_exist

	if name:
		return frappe.db.get_value(doctype, name, "parent")

	return False


def create_contact(doc):
	existing_contact = contact_exists(doc)
	if existing_contact:
		return existing_contact

	contact = frappe.new_doc("Contact")
	contact.update(
		{
			"first_name": doc.get("first_name"),
			"last_name": doc.get("last_name"),
			"salutation": doc.get("salutation"),
			"company_name": doc.get("organization") or doc.get("organization_name"),
			"gender": doc.get("gender"),
		}
	)

	if doc.get("email"):
		contact.append("email_ids", {"email_id": doc.get("email"), "is_primary": 1})

	if doc.get("mobile_no"):
		contact.append("phone_nos", {"phone": doc.get("mobile_no"), "is_primary_mobile_no": 1})

	contact.insert(ignore_permissions=True)
	contact.reload()  # load changes by hooks on contact

	return contact.name


@frappe.whitelist()
def create_deal(doc: dict):
	deal = frappe.new_doc("CRM Deal")

	contact = doc.get("contact")
	if not contact and (
		doc.get("first_name") or doc.get("last_name") or doc.get("email") or doc.get("mobile_no")
	):
		contact = create_contact(doc)

	deal.update(
		{
			"organization": doc.get("organization") or create_organization(doc),
			"contacts": [{"contact": contact, "is_primary": 1}] if contact else [],
		}
	)

	doc.pop("organization", None)

	deal.update(doc)

	deal.insert(ignore_permissions=True)
	return deal.name
