import frappe

@frappe.whitelist()
def get_default_rent_amount():
    settings = frappe.get_single("Airport Shop Management Settings")
    return settings.default_rent_amount or 0
