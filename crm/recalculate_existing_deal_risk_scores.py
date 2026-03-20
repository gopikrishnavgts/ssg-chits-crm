import frappe

def execute():
	"""Recalculate risk scores for all existing deals"""

	print("Recalculating risk scores for existing deals...\n")

	# Get all deals
	deals = frappe.get_all("CRM Deal", fields=["name"])

	if not deals:
		print("  No deals found")
		return

	print(f"Found {len(deals)} deals to process\n")

	updated = 0
	skipped = 0

	for deal_info in deals:
		try:
			# Load the deal
			deal = frappe.get_doc("CRM Deal", deal_info.name)

			# Save it to trigger the risk calculation
			# This will call validate() which calculates the scores
			deal.save(ignore_permissions=True)

			print(f"  ✓ {deal.name:25s} Score: {deal.total_risk_score or 0}/100  Level: {deal.risk_level or 'N/A'}")
			updated += 1

		except Exception as e:
			print(f"  ✗ {deal_info.name:25s} Error: {str(e)}")
			skipped += 1

	frappe.db.commit()

	print(f"\n{'='*60}")
	print(f"Summary:")
	print(f"  Updated: {updated}")
	print(f"  Skipped: {skipped}")
	print(f"{'='*60}")

	return updated
