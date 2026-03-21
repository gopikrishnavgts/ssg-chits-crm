import frappe
import json

def execute():
	"""Export current Deal field layout"""
	layout_doc = frappe.get_doc("CRM Fields Layout", "CRM Deal-Data Fields")
	layout = json.loads(layout_doc.layout)
	print(json.dumps(layout, indent=2))
