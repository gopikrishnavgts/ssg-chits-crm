import frappe

def execute():
    """Add remaining missing fields to CRM Deal that were referenced in layout but not created"""

    print("Adding missing fields to CRM Deal (Part 2)...")

    # Define fields to add
    fields_to_add = [
        # Financial Information Section (after member kyc section)
        {
            "dt": "CRM Deal",
            "fieldname": "financial_information_section",
            "label": "Financial Information",
            "fieldtype": "Section Break",
            "insert_after": "member_kyc_section",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "monthly_income_range",
            "label": "Monthly Income (Approx)",
            "fieldtype": "Select",
            "options": "\nBelow ₹1,00,000\n₹1,00,000 - ₹3,00,000\n₹3,00,000 - ₹5,00,000\n₹5,00,000 - ₹10,00,000\nAbove ₹10,00,000",
            "insert_after": "financial_information_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "monthly_savings_capacity",
            "label": "Monthly Savings Capacity",
            "fieldtype": "Select",
            "options": "\nBelow ₹5,000\n₹5,000 - ₹10,000\n₹10,000 - ₹25,000\nAbove ₹25,000",
            "insert_after": "monthly_income_range"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_financial",
            "fieldtype": "Column Break",
            "insert_after": "monthly_savings_capacity"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "existing_chits_participating",
            "label": "Existing Chits Participating",
            "fieldtype": "Select",
            "options": "\nNone\n1 Chit\n2 Chits\n3+ More",
            "insert_after": "column_break_financial"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "existing_chit_id",
            "label": "Existing Chit ID(s)",
            "fieldtype": "Small Text",
            "description": "Enter the Chit ID(s) - one per line if multiple",
            "depends_on": "eval:doc.existing_chits_participating && doc.existing_chits_participating != 'None'",
            "insert_after": "existing_chits_participating"
        },

        # Banking Details Section (insert after bank_branch which already exists)
        {
            "dt": "CRM Deal",
            "fieldname": "banking_section",
            "label": "Banking Details",
            "fieldtype": "Section Break",
            "insert_after": "existing_chit_id",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "bank_name",
            "label": "Bank Name",
            "fieldtype": "Data",
            "insert_after": "banking_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "account_number",
            "label": "Account Number",
            "fieldtype": "Data",
            "insert_after": "bank_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_banking",
            "fieldtype": "Column Break",
            "insert_after": "account_number"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "ifsc_code",
            "label": "IFSC Code",
            "fieldtype": "Data",
            "insert_after": "column_break_banking"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "bank_branch",
            "label": "Bank Branch",
            "fieldtype": "Data",
            "insert_after": "ifsc_code"
        },

        # Existing Financial Commitments Section
        {
            "dt": "CRM Deal",
            "fieldname": "existing_loan_emi_section",
            "label": "Existing Financial Commitments",
            "fieldtype": "Section Break",
            "insert_after": "preferred_payment_method",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "existing_loan_emi_details",
            "label": "Loan / EMI Details",
            "fieldtype": "Table",
            "options": "CRM Loan EMI Details",
            "insert_after": "existing_loan_emi_section"
        },

        # References Section
        {
            "dt": "CRM Deal",
            "fieldname": "references_section",
            "label": "References",
            "fieldtype": "Section Break",
            "insert_after": "existing_loan_emi_details",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "reference_name",
            "label": "Reference Name",
            "fieldtype": "Data",
            "insert_after": "references_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "reference_mobile",
            "label": "Reference Mobile Number",
            "fieldtype": "Data",
            "options": "Phone",
            "insert_after": "reference_name"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_reference",
            "fieldtype": "Column Break",
            "insert_after": "reference_mobile"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "reference_relationship",
            "label": "Relationship with Reference",
            "fieldtype": "Data",
            "insert_after": "column_break_reference"
        },

        # Chit Interest Details Section
        {
            "dt": "CRM Deal",
            "fieldname": "chit_interest_section",
            "label": "Chit Interest Details",
            "fieldtype": "Section Break",
            "insert_after": "lic_government_bond",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "purpose_of_joining",
            "label": "Purpose of Joining the Chit",
            "fieldtype": "Select",
            "options": "\nBusiness Investment\nHouse Construction\nMarriage Expenses\nEducation\nSavings\nEmergency Fund\nOther",
            "insert_after": "chit_interest_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "expected_time_to_take_amount",
            "label": "Expected Time to Take Chit Amount",
            "fieldtype": "Select",
            "options": "\nImmediately (1-6)\nMiddle Months (7-15)\nEnd of Chit (16-20)",
            "insert_after": "purpose_of_joining"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_chit",
            "fieldtype": "Column Break",
            "insert_after": "expected_time_to_take_amount"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_scheme_preference",
            "label": "Chit Scheme Preference",
            "fieldtype": "Select",
            "options": "\n₹1,00,000\n₹2,00,000\n₹5,00,000\n₹10,00,000\nOther",
            "insert_after": "column_break_chit"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "comfortable_monthly_installment",
            "label": "Comfortable Monthly Installment",
            "fieldtype": "Currency",
            "insert_after": "chit_scheme_preference"
        },

        # Chit Group Assignment Section
        {
            "dt": "CRM Deal",
            "fieldname": "chit_group_section",
            "label": "Chit Group Assignment",
            "fieldtype": "Section Break",
            "insert_after": "comfortable_monthly_installment",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_group",
            "label": "Chit Group",
            "fieldtype": "Link",
            "options": "Chit Group",
            "insert_after": "chit_group_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_duration",
            "label": "Duration (Months)",
            "fieldtype": "Int",
            "fetch_from": "chit_group.duration_months",
            "read_only": 1,
            "insert_after": "chit_group"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_start_date",
            "label": "Chit Start Date",
            "fieldtype": "Date",
            "fetch_from": "chit_group.start_date",
            "read_only": 1,
            "insert_after": "chit_duration"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_chit_group",
            "fieldtype": "Column Break",
            "insert_after": "chit_start_date"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "chit_installment_amount",
            "label": "Chit Installment Amount",
            "fieldtype": "Currency",
            "fetch_from": "chit_group.installment_amount",
            "read_only": 1,
            "insert_after": "column_break_chit_group"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "total_chit_amount",
            "label": "Total Chit Amount",
            "fieldtype": "Currency",
            "fetch_from": "chit_group.chit_amount",
            "read_only": 1,
            "insert_after": "chit_installment_amount"
        },

        # Subscription Details Section
        {
            "dt": "CRM Deal",
            "fieldname": "subscription_section",
            "label": "Subscription Details",
            "fieldtype": "Section Break",
            "insert_after": "total_chit_amount",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "subscription_number",
            "label": "Subscription Number",
            "fieldtype": "Data",
            "insert_after": "subscription_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_subscription",
            "fieldtype": "Column Break",
            "insert_after": "subscription_number"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "ticket_number",
            "label": "Ticket Number",
            "fieldtype": "Data",
            "insert_after": "column_break_subscription"
        },

        # KYC Documents (add missing document fields)
        {
            "dt": "CRM Deal",
            "fieldname": "member_kyc_section",
            "label": "KYC Documents",
            "fieldtype": "Section Break",
            "insert_after": "years_at_current_address",
            "collapsible": 1
        },
        {
            "dt": "CRM Deal",
            "fieldname": "aadhaar_number",
            "label": "Aadhaar Number",
            "fieldtype": "Data",
            "insert_after": "member_kyc_section"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "pan_number",
            "label": "PAN Number",
            "fieldtype": "Data",
            "insert_after": "aadhaar_number"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "column_break_kyc",
            "fieldtype": "Column Break",
            "insert_after": "pan_number"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "aadhaar_document",
            "label": "Aadhaar Document",
            "fieldtype": "Attach",
            "insert_after": "column_break_kyc"
        },
        {
            "dt": "CRM Deal",
            "fieldname": "pan_document",
            "label": "PAN Document",
            "fieldtype": "Attach",
            "insert_after": "aadhaar_document"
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

    print(f"\n✓ Additional fields added to CRM Deal:")
    print(f"  Created: {created_count}")
    print(f"  Skipped: {skipped_count}")
    print(f"  Total: {len(fields_to_add)}")
