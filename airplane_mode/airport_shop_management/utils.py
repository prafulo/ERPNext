import frappe

def send_monthly_rent_reminders():
    """Send rent reminder emails to tenants every month if reminders are enabled."""
    # Fetch your global settings
    settings = frappe.get_single("Airport Shop Management Settings")

    # Check if reminders are enabled
    if not getattr(settings, "rent_reminder_enabled", False):
        frappe.logger().info("Rent reminders are disabled in Airport Shop Management Settings.")
        return

    # Get all active contracts
    contracts = frappe.get_all("Shop Contract", filters={"contract_status": "Active"})
    if not contracts:
        frappe.logger().info("No active shop contracts found.")
        return

    for contract in contracts:
        try:
            doc = frappe.get_doc("Shop Contract", contract.name)
            tenant = frappe.get_doc("Shop Tenant", doc.tenant)

            # Skip if tenant email is missing
            if not tenant.email:
                frappe.logger().warn(f"Tenant {tenant.name} has no email, skipping reminder.")
                continue

            # Prepare email contents
            due_date = doc.contract_end_date or "N/A"
            subject = f"Rent Due Reminder for {doc.shop}"
            message = (
                f"Dear {tenant.tenant_name},\n\n"
                f"Your monthly rent of ₹{doc.rent_amount} for shop '{doc.shop}' "
                f"is due by {due_date}.\nPlease ensure payment on time to avoid penalties.\n\n"
                "Thank you,\nAirport Management"
            )

            # Send the email
            frappe.sendmail(
                recipients=[tenant.email],
                subject=subject,
                message=message
            )

        except Exception as e:
            frappe.log_error(str(e), "Error in Rent Reminder Scheduler")

    frappe.logger().info("Monthly rent reminders sent successfully.")
