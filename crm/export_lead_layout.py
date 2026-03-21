import frappe
import json

def execute():
	"""Export current Lead field layout"""
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Lead-Data Fields")
	layout = json.loads(layout_doc.layout)
	print(json.dumps(layout, indent=2))
