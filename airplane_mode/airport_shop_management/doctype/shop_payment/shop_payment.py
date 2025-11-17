# Copyright (c) 2025, Globizs and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
#class ShopPayment(Document):
#pass
class ShopPayment(Document):

    def send_monthly_rent_reminders():
    # Check if rent reminders are enabled in settings
        settings = frappe.get_single("Airport Shop Management Settings")
        
        # Exit early if rent reminders are disabled
        if not settings.rent_reminder_enabled:
            frappe.log_error("Rent reminders are disabled in settings", "Rent Reminder")
            return
          
    contracts = frappe.get_all("Shop Contract", filters={"contract_status": "Active"})
    for contract in contracts:
        doc = frappe.get_doc("Shop Contract", contract.name)
        tenant = frappe.get_doc("Shop Tenant", doc.name)
        # Compose message
        subject = f"Airport Shop Rent Due Reminder for {doc.shop}"
        message = (
            f"Dear {tenant.contact_person},\n\n"
            f"Your rent of ₹{doc.rent_amount} for shop '{doc.shop}' is due by {contract_end_date}.\n"
            "Please ensure timely payment to avoid penalties.\n\n"
            "Regards,\nAirport Management"
        )
        # Send email
        frappe.sendmail(
            recipients=[tenant.email],
            subject=subject,
            message=message
        )



