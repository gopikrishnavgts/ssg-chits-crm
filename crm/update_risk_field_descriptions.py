import frappe
import json

def execute():
    """Update risk evaluation field descriptions with detailed scoring guidelines"""

    print("Updating risk field descriptions...")

    # Read current doctype
    doctype_path = frappe.get_app_path("crm", "fcrm", "doctype", "crm_deal", "crm_deal.json")
    with open(doctype_path, 'r') as f:
        doctype_data = json.load(f)

    # Detailed descriptions based on Scoring.pdf
    field_descriptions = {
        "identity_stability_score": "AUTO-CALCULATED (0-15): Own house+5yrs+KYC=15 | Rented+3yrs+KYC=12 | Rented 1-3yrs=8 | Recently shifted=4 | No address=0",
        "income_stability_score": "AUTO-CALCULATED (0-20): Govt/Stable=20 | Private 3+yrs=17 | Business 5+yrs=15 | Business 2-5yrs=11 | Self-employed=6 | Unclear=0",
        "payment_capacity_score": "AUTO-CALCULATED (0-20): Installment <15% income=20 | 15-25%=15 | 25-35%=8 | >35%=3 | No proof=0",
        "existing_liabilities_score": "AUTO-CALCULATED (0-15): No liabilities=15 | 1 EMI=12 | 2 obligations=8 | 3+ obligations=4 | Heavy debt=0",
        "surety_strength_score": "AUTO-CALCULATED (0-20): Property/FD backed=20 | Two strong guarantors=16 | One strong+moderate=12 | Weak=6 | None=0",
        "references_score": "AUTO-CALCULATED (0-10): Strong known family=10 | Good community=8 | Acceptable=5 | Unknown but no negatives=3 | Negative=0",
        "total_risk_score": "AUTO-CALCULATED (0-100): Sum of all scores above",
        "risk_level": "AUTO-SET: 80-100=Low Risk | 60-79=Medium Risk | <60=High Risk"
    }

    # Update field descriptions and make score fields read-only
    updated_count = 0
    for field in doctype_data["fields"]:
        if field["fieldname"] in field_descriptions:
            field["description"] = field_descriptions[field["fieldname"]]
            # Make individual score fields read-only (they'll be auto-calculated)
            if field["fieldname"] != "risk_level" and field["fieldname"] != "total_risk_score":
                field["read_only"] = 1
            updated_count += 1
            print(f"  ✓ Updated {field['fieldname']}")

    # Write updated doctype
    with open(doctype_path, 'w') as f:
        json.dump(doctype_data, f, indent=1)

    print(f"\n✓ Updated {updated_count} field descriptions")
    print("  Note: All score fields are now read-only (auto-calculated)")

    return updated_count
