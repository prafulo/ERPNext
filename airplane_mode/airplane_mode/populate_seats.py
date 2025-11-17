import frappe
import random

def execute():
    """
    Populate seat field for all existing Airplane Ticket documents
    that don't have a seat assigned.
    """
    # Get all Airplane Ticket documents that don't have a seat assigned
    tickets = frappe.db.get_all(
        "Airplane Ticket",
        filters={"seat": ["in", [None, ""]]},
        fields=["name"]
    )
    
    if not tickets:
        print("No tickets found without seat assignments.")
        return
    
    print(f"Found {len(tickets)} tickets without seat assignments. Assigning seats...")
    
    # Track assigned seats to avoid duplicates within the same flight
    flight_seats = {}
    
    for ticket in tickets:
        # Get the ticket document
        ticket_doc = frappe.get_doc("Airplane Ticket", ticket.name)
        
        # Generate unique seat for this flight
        new_seat = generate_unique_seat(ticket_doc.flight, flight_seats)
        
        # Update the seat field directly in database (faster than save())
        frappe.db.set_value("Airplane Ticket", ticket.name, "seat", new_seat)
        
        print(f"Assigned seat {new_seat} to ticket {ticket.name}")
    
    # Commit changes to database
    frappe.db.commit()
    
    print(f"Successfully assigned seats to {len(tickets)} tickets.")

def generate_unique_seat(flight, flight_seats):
    """
    Generate a unique seat number in format: <random-integer><random-capital-alphabet-A-to-E>
    Ensures no duplicate seats for the same flight.
    """
    max_attempts = 100
    attempts = 0
    
    # Initialize flight seat tracking
    if flight not in flight_seats:
        flight_seats[flight] = set()
        
        # Get existing seats for this flight to avoid conflicts
        existing_seats = frappe.db.get_list(
            "Airplane Ticket",
            filters={"flight": flight, "seat": ["!=", ""]},
            fields=["seat"]
        )
        
        for seat_data in existing_seats:
            if seat_data.seat:
                flight_seats[flight].add(seat_data.seat)
    
    while attempts < max_attempts:
        # Generate random seat number
        random_number = random.randint(1, 99)
        random_letter = random.choice(['A', 'B', 'C', 'D', 'E'])
        proposed_seat = f"{random_number}{random_letter}"
        
        # Check if seat is unique for this flight
        if proposed_seat not in flight_seats[flight]:
            flight_seats[flight].add(proposed_seat)
            return proposed_seat
            
        attempts += 1
    
    # Fallback: use timestamp-based seat if all attempts failed
    import time
    fallback_seat = f"{int(time.time()) % 99}A"
    flight_seats[flight].add(fallback_seat)
    return fallback_seat
