import frappe

def execute():
    """Add missing fields to CRM Deal that exist in Lead"""

    print("Adding missing fields to CRM Deal...")

    # Define fields to add
    fields_to_add = [
        # Personal Information (additional fields)
        {
            "dt": "CRM Deal",
            "fieldname": "father_name",
            "label": "Father's Name",
            "fieldtype": "Data",
            "insert_after": "marital_status"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "spouse_name",
            "label": "Spouse Name",
            "fieldtype": "Data",
            "insert_after": "father_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "number_of_dependents",
            "label": "Number of Dependents",
            "fieldtype": "Int",
            "insert_after": "spouse_name"
        },

        # Address Details (full structure)
        {
            "dt": "CRM Deal",
            "fieldname": "address_details_section",
            "label": "Address Details",
            "fieldtype": "Section Break",
            "insert_after": "member_kyc_section",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "same_as_permanent_address",
            "label": "Current Address Same as Permanent Address",
            "fieldtype": "Check",
            "insert_after": "address_details_section",
            "default": "0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_address_line_1",
            "label": "Permanent Address Line 1",
            "fieldtype": "Data",
            "insert_after": "same_as_permanent_address"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_address_line_2",
            "label": "Permanent Address Line 2",
            "fieldtype": "Data",
            "insert_after": "permanent_address_line_1"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_city",
            "label": "Permanent City",
            "fieldtype": "Data",
            "insert_after": "permanent_address_line_2"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_state",
            "label": "Permanent State",
            "fieldtype": "Data",
            "insert_after": "permanent_city"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_perm_address",
            "fieldtype": "Column Break",
            "insert_after": "permanent_state"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_pincode",
            "label": "Permanent PIN Code",
            "fieldtype": "Data",
            "insert_after": "column_break_perm_address"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_country",
            "label": "Permanent Country",
            "fieldtype": "Link",
            "options": "Country",
            "default": "India",
            "insert_after": "permanent_pincode"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "permanent_address_proof_document",
            "label": "Permanent Address Proof Document",
            "fieldtype": "Attach",
            "insert_after": "permanent_country"
        },

        # Current Address Section
        {
            "dt": "CRM Deal",
            "fieldname": "current_address_section",
            "label": "Current Address",
            "fieldtype": "Section Break",
            "insert_after": "permanent_address_proof_document",
            "collapsible": 1,
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_address_line_1",
            "label": "Current Address Line 1",
            "fieldtype": "Data",
            "insert_after": "current_address_section",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_address_line_2",
            "label": "Current Address Line 2",
            "fieldtype": "Data",
            "insert_after": "current_address_line_1",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_city",
            "label": "Current City",
            "fieldtype": "Data",
            "insert_after": "current_address_line_2",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_state",
            "label": "Current State",
            "fieldtype": "Data",
            "insert_after": "current_city",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_curr_address",
            "fieldtype": "Column Break",
            "insert_after": "current_state"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_pincode",
            "label": "Current PIN Code",
            "fieldtype": "Data",
            "insert_after": "column_break_curr_address",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_country",
            "label": "Current Country",
            "fieldtype": "Link",
            "options": "Country",
            "default": "India",
            "insert_after": "current_pincode",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "current_address_proof_document",
            "label": "Current Address Proof Document",
            "fieldtype": "Attach",
            "insert_after": "current_country",
            "depends_on": "eval:doc.same_as_permanent_address==0"
        },

        # Employment Details (complete)
        {
            "dt": "CRM Deal",
            "fieldname": "employment_section",
            "label": "Employment / Business Details",
            "fieldtype": "Section Break",
            "insert_after": "current_address_proof_document",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "occupation_type",
            "label": "Occupation Type",
            "fieldtype": "Select",
            "options": "Salaried\nSelf-Employed\nBusiness\nProfessional\nRetired\nHomemaker\nStudent\nOther",
            "insert_after": "employment_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "company_business_name",
            "label": "Company / Business Name",
            "fieldtype": "Data",
            "insert_after": "occupation_type"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "job_business_role",
            "label": "Job Title / Business Role",
            "fieldtype": "Data",
            "insert_after": "company_business_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_employment",
            "fieldtype": "Column Break",
            "insert_after": "job_business_role"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "years_in_current_job",
            "label": "Years in Current Job/Business",
            "fieldtype": "Float",
            "insert_after": "column_break_employment"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "office_business_address",
            "label": "Office / Business Address",
            "fieldtype": "Small Text",
            "insert_after": "years_in_current_job"
        },

        # Residence Stability
        {
            "dt": "CRM Deal",
            "fieldname": "residence_section",
            "label": "Residence Stability",
            "fieldtype": "Section Break",
            "insert_after": "office_business_address",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "residence_type",
            "label": "Residence Type",
            "fieldtype": "Select",
            "options": "Owned\nRented\nParental\nCompany Provided\nOther",
            "insert_after": "residence_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "years_at_current_address",
            "label": "Years at Current Address",
            "fieldtype": "Float",
            "insert_after": "residence_type"
        },

        # Banking Details (additional)
        {
            "dt": "CRM Deal",
            "fieldname": "preferred_payment_method",
            "label": "Preferred Payment Method",
            "fieldtype": "Select",
            "options": "Bank Transfer\nCheque\nCash\nUPI\nOther",
            "insert_after": "bank_branch"
        },

        # Existing Loans/EMI (this needs a child table - will add separately)

        # Guarantor/Surety Section 1
        {
            "dt": "CRM Deal",
            "fieldname": "guarantor_section_1",
            "label": "Guarantor / Surety Information 1",
            "fieldtype": "Section Break",
            "insert_after": "preferred_payment_method",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_1_name",
            "label": "Surety 1 Name",
            "fieldtype": "Data",
            "insert_after": "guarantor_section_1"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_1_relationship",
            "label": "Surety 1 Relationship",
            "fieldtype": "Data",
            "insert_after": "surety_1_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_1_mobile",
            "label": "Surety 1 Mobile Number",
            "fieldtype": "Data",
            "options": "Phone",
            "insert_after": "surety_1_relationship"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_surety_1",
            "fieldtype": "Column Break",
            "insert_after": "surety_1_mobile"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_1_occupation",
            "label": "Surety 1 Occupation",
            "fieldtype": "Data",
            "insert_after": "column_break_surety_1"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_1_property_details",
            "label": "Surety 1 Property Details",
            "fieldtype": "Small Text",
            "insert_after": "surety_1_occupation"
        },

        # Guarantor/Surety Section 2
        {
            "dt": "CRM Deal",
            "fieldname": "guarantor_section_2",
            "label": "Guarantor / Surety Information 2",
            "fieldtype": "Section Break",
            "insert_after": "surety_1_property_details",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_2_name",
            "label": "Surety 2 Name",
            "fieldtype": "Data",
            "insert_after": "guarantor_section_2"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_2_relationship",
            "label": "Surety 2 Relationship",
            "fieldtype": "Data",
            "insert_after": "surety_2_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_2_mobile",
            "label": "Surety 2 Mobile Number",
            "fieldtype": "Data",
            "options": "Phone",
            "insert_after": "surety_2_relationship"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_surety_2",
            "fieldtype": "Column Break",
            "insert_after": "surety_2_mobile"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_2_occupation",
            "label": "Surety 2 Occupation",
            "fieldtype": "Data",
            "insert_after": "column_break_surety_2"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "surety_2_property_details",
            "label": "Surety 2 Property Details",
            "fieldtype": "Small Text",
            "insert_after": "surety_2_occupation"
        },

        # Surety/Security Details
        {
            "dt": "CRM Deal",
            "fieldname": "security_details_section",
            "label": "Surety / Security Details",
            "fieldtype": "Section Break",
            "insert_after": "surety_2_property_details",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_pledge",
            "label": "Chit Pledge",
            "fieldtype": "Check",
            "insert_after": "security_details_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "property_document",
            "label": "Property Document",
            "fieldtype": "Check",
            "insert_after": "chit_pledge"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_security",
            "fieldtype": "Column Break",
            "insert_after": "property_document"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "fixed_deposit",
            "label": "Fixed Deposit",
            "fieldtype": "Check",
            "insert_after": "column_break_security"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "lic_government_bond",
            "label": "LIC / Government Bond",
            "fieldtype": "Check",
            "insert_after": "fixed_deposit"
        },

        # Approval Section
        {
            "dt": "CRM Deal",
            "fieldname": "approval_section",
            "label": "Approval Details",
            "fieldtype": "Section Break",
            "insert_after": "lic_government_bond",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "approved_chit_scheme",
            "label": "Approved Chit Scheme",
            "fieldtype": "Data",
            "insert_after": "approval_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "approved_by",
            "label": "Approved By",
            "fieldtype": "Link",
            "options": "User",
            "insert_after": "approved_chit_scheme"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_approval",
            "fieldtype": "Column Break",
            "insert_after": "approved_by"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "approval_date",
            "label": "Approval Date",
            "fieldtype": "Date",
            "insert_after": "column_break_approval"
        },

        # Source Tracking
        {
            "dt": "CRM Deal",
            "fieldname": "referred_by",
            "label": "Referred By",
            "fieldtype": "Data",
            "insert_after": "approval_date"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "route",
            "label": "Route",
            "fieldtype": "Data",
            "insert_after": "referred_by"
        },
    ]

    created_count = 0
    skipped_count = 0

    for field in fields_to_add:
        fieldname = field["fieldname"]

        # Check if field already exists
        if frappe.db.exists("Custom Field", {"dt": "CRM Deal", "fieldname": fieldname}):
            print(f"  ⊘ Skipping {fieldname} (already exists)")
            skipped_count += 1
            continue

        # Create custom field
        custom_field = frappe.new_doc("Custom Field")
        custom_field.update(field)
        custom_field.insert(ignore_permissions=True)
        created_count += 1
        print(f"  ✓ Added {fieldname}")

    frappe.db.commit()

    print(f"\n✓ Fields added to CRM Deal:")
    print(f"  Created: {created_count}")
    print(f"  Skipped: {skipped_count}")
    print(f"  Total: {len(fields_to_add)}")
