import frappe

def update_gate_in_tickets(flight_name, new_gate):
    """Updates gate numbers for all tickets linked to a specific flight."""
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"flight": flight_name},
        fields=["name"]
    )

    for ticket in tickets:
        ticket_doc = frappe.get_doc("Airplane Ticket", ticket.name)
        ticket_doc.gate_number = new_gate
        ticket_doc.save(ignore_permissions=True)

    frappe.db.commit()
    frappe.logger().info(f"Updated gate number in {len(tickets)} tickets for flight {flight_name}.")
