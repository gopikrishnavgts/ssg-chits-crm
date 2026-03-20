import frappe
import json

def execute():
    """Update CRM Deal layout with all detailed sections"""

    print("Updating CRM Deal layout...")

    # Get the layout document
    layout_name = "CRM Deal-Data Fields"

    if not frappe.db.exists("CRM Fields Layout", layout_name):
        print(f"  Layout '{layout_name}' not found. Creating new layout...")
        layout_doc = frappe.new_doc("CRM Fields Layout")
        layout_doc.dt = "CRM Deal"
        layout_doc.type = "Data Fields"
    else:
        layout_doc = frappe.get_doc("CRM Fields Layout", layout_name)

    # Complete layout structure with all sections
    new_layout = [{
        "label": "Deal Details",
        "sections": [
            {
                "label": "Details",
                "opened": True,
                "columns": [
                    {
                        "fields": ["organization", "website", "territory"]
                    },
                    {
                        "fields": ["annual_revenue", "deal_owner", "probability"]
                    },
                    {
                        "fields": ["next_step", "closed_date"]
                    }
                ]
            },
            {
                "label": "Products",
                "opened": True,
                "columns": [
                    {
                        "fields": ["products"]
                    }
                ]
            },
            {
                "label": "Member Details",
                "opened": True,
                "columns": [
                    {
                        "fields": ["salutation", "first_name", "last_name", "email", "mobile_no"]
                    },
                    {
                        "fields": ["alternate_number", "date_of_birth", "age", "gender"]
                    }
                ]
            },
            {
                "label": "Personal Information",
                "opened": False,
                "columns": [
                    {
                        "fields": ["marital_status", "father_name"]
                    },
                    {
                        "fields": ["spouse_name", "number_of_dependents"]
                    }
                ]
            },
            {
                "label": "Address Details",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "same_as_permanent_address",
                            "permanent_address_line_1",
                            "permanent_address_line_2",
                            "permanent_city",
                            "permanent_state"
                        ]
                    },
                    {
                        "fields": [
                            "permanent_pincode",
                            "permanent_country",
                            "permanent_address_proof_document"
                        ]
                    }
                ]
            },
            {
                "label": "Current Address",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "current_address_line_1",
                            "current_address_line_2",
                            "current_city",
                            "current_state"
                        ]
                    },
                    {
                        "fields": [
                            "current_pincode",
                            "current_country",
                            "current_address_proof_document"
                        ]
                    }
                ]
            },
            {
                "label": "KYC Documents",
                "opened": False,
                "columns": [
                    {
                        "fields": ["aadhaar_number", "pan_number"]
                    },
                    {
                        "fields": ["aadhaar_document", "pan_document"]
                    }
                ]
            },
            {
                "label": "Employment / Business Details",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "occupation_type",
                            "company_business_name",
                            "job_business_role"
                        ]
                    },
                    {
                        "fields": [
                            "years_in_current_job",
                            "office_business_address"
                        ]
                    }
                ]
            },
            {
                "label": "Financial Information",
                "opened": False,
                "columns": [
                    {
                        "fields": ["monthly_income_range", "monthly_savings_capacity"]
                    },
                    {
                        "fields": ["existing_chits_participating", "existing_chit_id"]
                    }
                ]
            },
            {
                "label": "Banking Details",
                "opened": False,
                "columns": [
                    {
                        "fields": ["bank_name", "account_number"]
                    },
                    {
                        "fields": ["ifsc_code", "bank_branch", "preferred_payment_method"]
                    }
                ]
            },
            {
                "label": "Existing Financial Commitments",
                "opened": False,
                "columns": [
                    {
                        "fields": ["existing_loan_emi_details"]
                    }
                ]
            },
            {
                "label": "Residence Stability",
                "opened": False,
                "columns": [
                    {
                        "fields": ["residence_type"]
                    },
                    {
                        "fields": ["years_at_current_address"]
                    }
                ]
            },
            {
                "label": "References",
                "opened": False,
                "columns": [
                    {
                        "fields": ["reference_name", "reference_mobile"]
                    },
                    {
                        "fields": ["reference_relationship"]
                    }
                ]
            },
            {
                "label": "Guarantor / Surety Information 1",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "surety_1_name",
                            "surety_1_relationship",
                            "surety_1_mobile"
                        ]
                    },
                    {
                        "fields": [
                            "surety_1_occupation",
                            "surety_1_property_details"
                        ]
                    }
                ]
            },
            {
                "label": "Guarantor / Surety Information 2",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "surety_2_name",
                            "surety_2_relationship",
                            "surety_2_mobile"
                        ]
                    },
                    {
                        "fields": [
                            "surety_2_occupation",
                            "surety_2_property_details"
                        ]
                    }
                ]
            },
            {
                "label": "Surety / Security Details",
                "opened": False,
                "columns": [
                    {
                        "fields": ["chit_pledge", "property_document"]
                    },
                    {
                        "fields": ["fixed_deposit", "lic_government_bond"]
                    }
                ]
            },
            {
                "label": "Chit Interest Details",
                "opened": False,
                "columns": [
                    {
                        "fields": ["purpose_of_joining", "expected_time_to_take_amount"]
                    },
                    {
                        "fields": ["chit_scheme_preference", "comfortable_monthly_installment"]
                    }
                ]
            },
            {
                "label": "Chit Group Assignment",
                "opened": False,
                "columns": [
                    {
                        "fields": ["chit_group", "chit_duration", "chit_start_date"]
                    },
                    {
                        "fields": ["chit_installment_amount", "total_chit_amount"]
                    }
                ]
            },
            {
                "label": "Subscription Details",
                "opened": False,
                "columns": [
                    {
                        "fields": ["subscription_number", "ticket_number"]
                    }
                ]
            },
            {
                "label": "Approval Details",
                "opened": False,
                "columns": [
                    {
                        "fields": ["approved_chit_scheme", "approved_by"]
                    },
                    {
                        "fields": ["approval_date"]
                    }
                ]
            },
            {
                "label": "Source Tracking",
                "opened": False,
                "columns": [
                    {
                        "fields": ["referred_by", "route"]
                    }
                ]
            },
            {
                "label": "Internal Risk Evaluation (Office Use Only)",
                "opened": False,
                "columns": [
                    {
                        "fields": [
                            "identity_stability_score",
                            "income_stability_score",
                            "payment_capacity_score",
                            "existing_liabilities_score"
                        ]
                    },
                    {
                        "fields": [
                            "surety_strength_score",
                            "references_score",
                            "total_risk_score",
                            "risk_level"
                        ]
                    }
                ]
            }
        ]
    }]

    # Update layout
    layout_doc.layout = json.dumps(new_layout)
    layout_doc.save(ignore_permissions=True)
    frappe.db.commit()

    total_sections = len(new_layout[0]["sections"])

    print(f"\n✓ CRM Deal layout updated successfully")
    print(f"  Layout: {layout_name}")
    print(f"  Total sections: {total_sections}")
    print(f"\n  Sections:")
    for i, section in enumerate(new_layout[0]["sections"], 1):
        print(f"    {i:2d}. {section['label']}")

    return True
