import frappe
import json

def execute():
	"""Restore Lead layout from backup"""

	print("Restoring Lead layout from backup...")

	# Read the backup file
	with open('/Users/gopi/Projects/R/SSG/frappe-bench/backup_crm_lead_layout_20260320_090722.json', 'r') as f:
		backup_data = json.load(f)

	# Get the Lead Data Fields layout
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Lead-Data Fields")

	# Restore the layout
	layout_doc.layout = json.dumps(backup_data['layout'])
	layout_doc.save()
	frappe.db.commit()

	print("✓ Lead layout restored successfully from backup!")
	print(f"  Restored {len(backup_data['layout'][0]['sections'])} sections")
	print("\nSections restored:")
	for section in backup_data['layout'][0]['sections']:
		print(f"  - {section['label']}")
	print("\nPlease refresh your browser (Ctrl+Shift+R)")
