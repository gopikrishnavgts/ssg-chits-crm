import frappe

def execute():
	"""Regenerate field layouts for Lead and Deal"""

	print("Regenerating field layouts...")

	# Delete existing layouts
	for dt in ["CRM Lead", "CRM Deal"]:
		existing = frappe.get_all("CRM Fields Layout", filters={"dt": dt})
		for layout in existing:
			print(f"Deleting {layout.name}")
			frappe.delete_doc("CRM Fields Layout", layout.name, force=1)

	frappe.db.commit()

	# Run the patch to create default layouts
	from crm.patches.v1_0.create_default_fields_layout import execute as create_layouts
	create_layouts()

	print("\nField layouts regenerated successfully!")
	print("Please refresh your browser to see the updated forms.")
