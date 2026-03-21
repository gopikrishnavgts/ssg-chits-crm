import frappe
import json

def execute():
	"""Fix Lead field layout to show all 10 sections"""

	print("Fixing Lead field layout...")

	# Get the Lead Data Fields layout
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Lead-Data Fields")

	# Complete working layout from local (10 sections)
	complete_layout = [
		{
			"label": "Data",
			"name": "data",
			"sections": [
				{
					"label": "Details",
					"hideLabel": False,
					"columns": [
						{"fields": ["salutation", "first_name", "last_name"]},
						{"fields": ["email", "mobile_no", "alternate_number"]},
						{"fields": ["date_of_birth", "age", "gender"]}
					]
				},
				{
					"label": "Contact Information",
					"hideLabel": False,
					"columns": [
						{"fields": ["lead_owner", "source", "status"]},
						{"fields": ["phone", "lead_name"]}
					]
				},
				{
					"label": "Address Details",
					"hideLabel": False,
					"columns": [
						{"fields": ["address_line_1", "address_line_2", "city"]},
						{"fields": ["state", "pincode", "country"]}
					]
				},
				{
					"label": "Chit Interest",
					"hideLabel": False,
					"columns": [
						{"fields": ["purpose_of_joining", "expected_time_to_take_amount", "monthly_contribution"]},
						{"fields": ["chit_scheme_preference", "comfortable_monthly_installment", "referred_by"]}
					]
				},
				{
					"label": "Financial Information",
					"hideLabel": False,
					"columns": [
						{"fields": ["monthly_income_range", "monthly_savings_capacity"]},
						{"fields": ["existing_chits_participating", "existing_chit_id"]}
					]
				},
				{
					"label": "Banking Details",
					"hideLabel": False,
					"columns": [
						{"fields": ["bank_name", "bank_account_number"]},
						{"fields": ["ifsc_code", "bank_branch", "account_type"]}
					]
				},
				{
					"label": "KYC Documents",
					"hideLabel": False,
					"columns": [
						{"fields": ["pan_number", "aadhaar_number"]},
						{"fields": ["address_proof", "documents_verified", "kyc_verification_status"]}
					]
				},
				{
					"label": "Nominee Details",
					"hideLabel": False,
					"columns": [
						{"fields": ["nominee_name", "nominee_relationship", "nominee_contact"]},
						{"fields": ["nominee_aadhaar", "nominee_address"]}
					]
				},
				{
					"label": "References",
					"hideLabel": False,
					"columns": [
						{"fields": ["reference_type", "referrer_name", "referrer_contact"]},
						{"fields": ["referrer_member_id", "reference_name", "reference_contact", "reference_relationship"]}
					]
				},
				{
					"label": "Qualification & Approval",
					"hideLabel": False,
					"columns": [
						{"fields": ["qualified_by", "qualification_date", "qualification_reason"]},
						{"fields": ["approval_status", "approved_by", "approval_date", "rejection_reason"]}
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
	print(f"  Added 10 sections:")
	print("    1. Details")
	print("    2. Contact Information")
	print("    3. Address Details")
	print("    4. Chit Interest")
	print("    5. Financial Information")
	print("    6. Banking Details")
	print("    7. KYC Documents")
	print("    8. Nominee Details")
	print("    9. References")
	print("    10. Qualification & Approval")
	print("\nPlease refresh your browser (Ctrl+Shift+R or Cmd+Shift+R)")
