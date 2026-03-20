import frappe
import json

def execute():
    """Rebuild CRM Lead layout with only qualification fields"""

    print("Rebuilding CRM Lead layout...")

    # Get the layout document
    layout_name = "CRM Lead-Data Fields"

    if not frappe.db.exists("CRM Fields Layout", layout_name):
        print(f"  Layout '{layout_name}' not found. Skipping layout rebuild.")
        return

    layout_doc = frappe.get_doc("CRM Fields Layout", layout_name)

    # New simplified layout structure
    new_layout = [{
        "label": "Lead Details",
        "tabs": [
            {
                "label": "Details",
                "sections": [
                    {
                        "label": "Basic Information",
                        "columns": [
                            {
                                "fields": ["organization", "website", "industry"]
                            },
                            {
                                "fields": ["territory", "job_title", "lead_owner", "source"]
                            }
                        ]
                    },
                    {
                        "label": "Financial Information (Basic)",
                        "opened": True,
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
                        "label": "Chit Interest Details",
                        "opened": True,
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
                        "label": "Source Tracking",
                        "opened": False,
                        "columns": [
                            {
                                "fields": ["referred_by", "route"]
                            }
                        ]
                    }
                ]
            },
            {
                "label": "Person",
                "sections": [
                    {
                        "label": "Personal Details",
                        "columns": [
                            {
                                "fields": ["salutation", "first_name", "last_name", "email", "mobile_no"]
                            },
                            {
                                "fields": ["alternate_number", "date_of_birth", "age", "gender"]
                            }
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

    print(f"\n✓ CRM Lead layout rebuilt successfully")
    print(f"  Layout: {layout_name}")
    print(f"  Sections: {sum(len(tab.get('sections', [])) for tab_group in new_layout for tab in tab_group.get('tabs', []))}")
    print(f"\n  Structure:")
    print(f"    - Details Tab:")
    print(f"      • Basic Information")
    print(f"      • Financial Information (Basic)")
    print(f"      • Chit Interest Details")
    print(f"      • Source Tracking")
    print(f"    - Person Tab:")
    print(f"      • Personal Details")

    return True
