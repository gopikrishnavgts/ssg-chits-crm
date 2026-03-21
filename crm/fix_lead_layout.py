import frappe
import json

def execute():
	"""Fix Lead field layout to show all custom fields"""

	print("Fixing Lead field layout...")

	# Get the Lead Data Fields layout
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Lead-Data Fields")

	# Define the complete field layout structure
	complete_layout = [
		{
			"label": "Details",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Lead Owner", "fieldname": "lead_owner", "fieldtype": "Link"},
						{"label": "Source", "fieldname": "source", "fieldtype": "Link"}
					]
				}
			]
		},
		{
			"label": "Person",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Salutation", "fieldname": "salutation", "fieldtype": "Link"},
						{"label": "First Name", "fieldname": "first_name", "fieldtype": "Data"},
						{"label": "Last Name", "fieldname": "last_name", "fieldtype": "Data"},
						{"label": "Email", "fieldname": "email", "fieldtype": "Data"},
						{"label": "Mobile No", "fieldname": "mobile_no", "fieldtype": "Data"},
						{"label": "Alternate Number", "fieldname": "alternate_number", "fieldtype": "Data"},
						{"label": "Date of Birth", "fieldname": "date_of_birth", "fieldtype": "Date"},
						{"label": "Age", "fieldname": "age", "fieldtype": "Int"}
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
						{"label": "Monthly Income Range", "fieldname": "monthly_income_range", "fieldtype": "Select"},
						{"label": "Monthly Savings Capacity", "fieldname": "monthly_savings_capacity", "fieldtype": "Currency"},
						{"label": "Existing Chits Participating", "fieldname": "existing_chits_participating", "fieldtype": "Check"},
						{"label": "Existing Chit ID", "fieldname": "existing_chit_id", "fieldtype": "Data"}
					]
				}
			]
		},
		{
			"label": "Chit Interest",
			"opened": True,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Purpose of Joining", "fieldname": "purpose_of_joining", "fieldtype": "Select"},
						{"label": "Expected Time to Take Amount", "fieldname": "expected_time_to_take_amount", "fieldtype": "Select"},
						{"label": "Chit Scheme Preference", "fieldname": "chit_scheme_preference", "fieldtype": "Data"},
						{"label": "Comfortable Monthly Installment", "fieldname": "comfortable_monthly_installment", "fieldtype": "Currency"}
					]
				}
			]
		},
		{
			"label": "Organization",
			"opened": False,
			"columns": [
				{
					"label": "",
					"fields": [
						{"label": "Organization", "fieldname": "organization", "fieldtype": "Link"},
						{"label": "Website", "fieldname": "website", "fieldtype": "Data"},
						{"label": "Territory", "fieldname": "territory", "fieldtype": "Link"},
						{"label": "Industry", "fieldname": "industry", "fieldtype": "Link"},
						{"label": "Job Title", "fieldname": "job_title", "fieldtype": "Data"},
						{"label": "No of Employees", "fieldname": "no_of_employees", "fieldtype": "Select"},
						{"label": "Annual Revenue", "fieldname": "annual_revenue", "fieldtype": "Currency"}
					]
				}
			]
		}
	]

	# Update the layout
	layout_doc.layout = json.dumps(complete_layout)
	layout_doc.save()
	frappe.db.commit()

	print("✓ Lead field layout updated successfully!")
	print(f"  Added {len(complete_layout)} sections")
	print("\nPlease refresh your browser (Ctrl+Shift+R or Cmd+Shift+R)")
