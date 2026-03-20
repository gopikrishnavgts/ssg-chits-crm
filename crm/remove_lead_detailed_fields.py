import frappe
import json

def execute():
    """Remove detailed fields from CRM Lead, keeping only qualification fields"""

    print("Removing detailed fields from CRM Lead...")

    # Fields to keep in Lead (qualification only)
    fields_to_keep = [
        # Tabs
        "details", "person_tab", "organization_tab", "products_tab",
        "sla_tab", "log_tab", "syncing_tab", "lost_details_tab",

        # Details Tab Fields
        "organization", "website", "territory", "industry",
        "job_title", "source", "lead_owner",

        # Person Tab Fields
        "salutation", "first_name", "last_name", "email", "mobile_no",
        "column_break_person", "alternate_number", "date_of_birth", "age", "gender",

        # Financial Information (Basic - for qualification)
        "financial_information_section", "monthly_income_range",
        "monthly_savings_capacity", "column_break_financial",
        "existing_chits_participating", "existing_chit_id",

        # Chit Interest (Qualification)
        "chit_interest_section", "purpose_of_joining",
        "expected_time_to_take_amount", "column_break_chit",
        "chit_scheme_preference", "comfortable_monthly_installment",

        # Tracking
        "referred_by", "route",

        # Organization Tab Fields (standard CRM fields)
        "section_break_uixv", "naming_series", "lead_name", "middle_name",
        "phone", "column_break_dbsv", "status", "no_of_employees",
        "annual_revenue", "image", "converted",

        # Products Tab
        "products", "section_break_ggwh", "total", "column_break_uisv", "net_total",

        # SLA Tab
        "sla", "sla_creation", "column_break_ffnp", "sla_status",
        "communication_status", "response_details_section", "response_by",
        "column_break_pweh", "first_response_time", "first_responded_on",
        "section_break_xnpz", "rolling_responses", "section_break_kikl",
        "column_break_ygds", "last_response_time", "column_break_tcqb",
        "last_responded_on",

        # Log Tab
        "status_change_log",

        # Syncing Tab
        "facebook_lead_id", "column_break_ixmu", "facebook_form_id",

        # Lost Details Tab
        "lost_reason", "lost_notes"
    ]

    # Fields to remove (detailed collection)
    fields_to_remove = [
        # Personal Information (detailed)
        "personal_information_section", "marital_status", "number_of_dependents",
        "column_break_personal", "father_name", "spouse_name",

        # KYC Documents
        "kyc_documents_section", "aadhaar_number", "pan_number",
        "column_break_kyc", "aadhaar_document", "pan_document",

        # Address Details (all)
        "address_details_section", "same_as_permanent_address",
        "permanent_address_line_1", "permanent_address_line_2",
        "permanent_city", "permanent_state", "column_break_address",
        "permanent_pincode", "permanent_country", "permanent_address_proof_document",
        "current_address_section", "current_address_line_1", "current_address_line_2",
        "current_city", "current_state", "column_break_current_address",
        "current_pincode", "current_country", "current_address_proof_document",

        # Employment/Business Details
        "employment_business_section", "occupation_type", "company_business_name",
        "column_break_employment", "job_business_role", "years_in_current_job",
        "office_business_address",

        # Existing Loan/EMI
        "existing_loan_emi_section", "existing_loan_emi_details",

        # Residence Stability
        "residence_stability_section", "residence_type",
        "column_break_residence", "years_at_current_address",

        # Banking Details
        "banking_details_section", "bank_name", "account_number",
        "column_break_banking", "ifsc_code", "preferred_payment_method",

        # Guarantor/Surety
        "guarantor_surety_section", "surety_1_name", "surety_1_relationship",
        "surety_1_mobile", "column_break_surety1", "surety_1_occupation",
        "surety_1_property_details", "section_break_surety2", "surety_2_name",
        "surety_2_relationship", "surety_2_mobile", "column_break_surety2",
        "surety_2_occupation", "surety_2_property_details",

        # References
        "references_section", "reference_name", "reference_mobile",
        "column_break_reference", "reference_relationship",

        # Surety/Security Details
        "surety_security_section", "chit_pledge", "property_document",
        "column_break_security", "fixed_deposit", "lic_government_bond",

        # Approval
        "approval_section", "approved_chit_scheme", "approved_by",
        "column_break_approval", "approval_date"
    ]

    # Read current doctype
    doctype_path = frappe.get_app_path("crm", "fcrm", "doctype", "crm_lead", "crm_lead.json")
    with open(doctype_path, 'r') as f:
        doctype_data = json.load(f)

    # Filter field_order to keep only allowed fields
    original_field_order = doctype_data.get("field_order", [])
    new_field_order = [f for f in original_field_order if f in fields_to_keep]

    # Filter fields array to keep only allowed fields
    original_fields = doctype_data.get("fields", [])
    new_fields = [f for f in original_fields if f.get("fieldname") in fields_to_keep]

    # Update doctype
    doctype_data["field_order"] = new_field_order
    doctype_data["fields"] = new_fields

    # Write updated doctype
    with open(doctype_path, 'w') as f:
        json.dump(doctype_data, f, indent=1)

    removed_count = len(original_field_order) - len(new_field_order)

    print(f"\n✓ Removed detailed fields from CRM Lead:")
    print(f"  Original fields: {len(original_field_order)}")
    print(f"  Remaining fields: {len(new_field_order)}")
    print(f"  Removed: {removed_count}")
    print(f"\n  Fields removed from field_order:")

    removed_fields = [f for f in original_field_order if f not in new_field_order]
    for field in removed_fields:
        print(f"    - {field}")

    return True
