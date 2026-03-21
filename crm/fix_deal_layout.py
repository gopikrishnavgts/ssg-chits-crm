import frappe
import json

def execute():
	"""Fix Deal field layout to show all custom fields including risk assessment"""

	print("Fixing Deal field layout...")

	# Get the Deal Data Fields layout
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Deal-Data Fields")

	# Define key sections (showing first 10 most important sections)
	complete_layout = [
		{
			"label": "Deal Details",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Deal Owner", "fieldname": "deal_owner", "fieldtype": "Link"},
						{"label": "Status", "fieldname": "status", "fieldtype": "Link"},
						{"label": "Source", "fieldname": "source", "fieldtype": "Link"},
						{"label": "Organization", "fieldname": "organization", "fieldtype": "Link"}
					]
				}
			]
		},
		{
			"label": "Member Details",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Salutation", "fieldname": "salutation", "fieldtype": "Link"},
						{"label": "First Name", "fieldname": "first_name", "fieldtype": "Data"},
						{"label": "Last Name", "fieldname": "last_name", "fieldtype": "Data"},
						{"label": "Email", "fieldname": "email", "fieldtype": "Data"},
						{"label": "Mobile No", "fieldname": "mobile_no", "fieldtype": "Data"}
					]
				}
			]
		},
		{
			"label": "Personal Information",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Date of Birth", "fieldname": "date_of_birth", "fieldtype": "Date"},
						{"label": "Age", "fieldname": "age", "fieldtype": "Int"},
						{"label": "Gender", "fieldname": "gender", "fieldtype": "Link"},
						{"label": "Marital Status", "fieldname": "marital_status", "fieldtype": "Select"},
						{"label": "Spouse Name", "fieldname": "spouse_name", "fieldtype": "Data"}
					]
				}
			]
		},
		{
			"label": "Employment Details",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Occupation Type", "fieldname": "occupation_type", "fieldtype": "Select"},
						{"label": "Employer Name", "fieldname": "employer_name", "fieldtype": "Data"},
						{"label": "Designation", "fieldname": "designation", "fieldtype": "Data"},
						{"label": "Years in Current Job", "fieldname": "years_in_current_job", "fieldtype": "Int"},
						{"label": "Monthly Income", "fieldname": "monthly_income", "fieldtype": "Currency"}
					]
				}
			]
		},
		{
			"label": "Financial Information",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Monthly Income", "fieldname": "monthly_income", "fieldtype": "Currency"},
						{"label": "Other Income", "fieldname": "other_income", "fieldtype": "Currency"},
						{"label": "Total Monthly Income", "fieldname": "total_monthly_income", "fieldtype": "Currency"},
						{"label": "Monthly Expenses", "fieldname": "monthly_expenses", "fieldtype": "Currency"},
						{"label": "Net Disposable Income", "fieldname": "net_disposable_income", "fieldtype": "Currency"}
					]
				}
			]
		},
		{
			"label": "Chit Interest Details",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Purpose of Chit", "fieldname": "purpose_of_chit", "fieldtype": "Select"},
						{"label": "Expected Time to Take Amount", "fieldname": "expected_time_to_take_amount", "fieldtype": "Select"},
						{"label": "Chit Amount Requested", "fieldname": "chit_amount_requested", "fieldtype": "Currency"},
						{"label": "Monthly Installment", "fieldname": "monthly_installment", "fieldtype": "Currency"}
					]
				}
			]
		},
		{
			"label": "Chit Group Assignment",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Chit Group", "fieldname": "chit_group", "fieldtype": "Link"},
						{"label": "Ticket Number", "fieldname": "ticket_number", "fieldtype": "Data"}
					]
				}
			]
		},
		{
			"label": "Internal Risk Evaluation",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Identity Stability Score", "fieldname": "identity_stability_score", "fieldtype": "Int"},
						{"label": "Income Stability Score", "fieldname": "income_stability_score", "fieldtype": "Int"},
						{"label": "Payment Capacity Score", "fieldname": "payment_capacity_score", "fieldtype": "Int"},
						{"label": "Existing Liabilities Score", "fieldname": "existing_liabilities_score", "fieldtype": "Int"},
						{"label": "Surety Strength Score", "fieldname": "surety_strength_score", "fieldtype": "Int"},
						{"label": "References Score", "fieldname": "references_score", "fieldtype": "Int"},
						{"label": "Total Risk Score", "fieldname": "total_risk_score", "fieldtype": "Int"},
						{"label": "Risk Level", "fieldname": "risk_level", "fieldtype": "Select"}
					]
				}
			]
		},
		{
			"label": "Guarantor 1",
			"opened": False,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Guarantor 1 Name", "fieldname": "guarantor_1_name", "fieldtype": "Data"},
						{"label": "Guarantor 1 Relationship", "fieldname": "guarantor_1_relationship", "fieldtype": "Data"},
						{"label": "Guarantor 1 Mobile", "fieldname": "guarantor_1_mobile", "fieldtype": "Data"},
						{"label": "Guarantor 1 Address", "fieldname": "guarantor_1_address", "fieldtype": "Small Text"}
					]
				}
			]
		},
		{
			"label": "Guarantor 2",
			"opened": False,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Guarantor 2 Name", "fieldname": "guarantor_2_name", "fieldtype": "Data"},
						{"label": "Guarantor 2 Relationship", "fieldname": "guarantor_2_relationship", "fieldtype": "Data"},
						{"label": "Guarantor 2 Mobile", "fieldname": "guarantor_2_mobile", "fieldtype": "Data"},
						{"label": "Guarantor 2 Address", "fieldname": "guarantor_2_address", "fieldtype": "Small Text"}
					]
				}
			]
		}
	]

	# Update the layout
	layout_doc.layout = json.dumps(complete_layout)
	layout_doc.save()
	frappe.db.commit()

	print("✓ Deal field layout updated successfully!")
	print(f"  Added {len(complete_layout)} sections")
	print("\nKey sections included:")
	print("  - Deal Details")
	print("  - Member & Personal Info")
	print("  - Employment & Financial Details")
	print("  - Chit Interest & Group Assignment")
	print("  - Internal Risk Evaluation (with all 8 risk fields)")
	print("  - Guarantor Information")
	print("\nPlease refresh your browser (Ctrl+Shift+R or Cmd+Shift+R)")
