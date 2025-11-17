# Copyright (c) 2025, Globizs and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import random

#class AirplaneTicket(Document):
	#pass
class AirplaneTicket(Document):
    def before_insert(self):
        """Set random seat number before inserting document into database"""
        self.assign_random_seat()
    
    def assign_random_seat(self):
        """Generate and assign random seat in format: <random-integer><random-capital-letter-A-to-E>"""
        if not self.seat:  # Only assign if seat is not already set
            # Generate random integer (you can adjust range as needed)
            random_number = random.randint(1, 99)
            
            # Generate random capital letter from A to E
            random_letter = random.choice(['A', 'B', 'C', 'D', 'E'])
            
            # Combine to create seat number
            self.seat = f"{random_number}{random_letter}"
    
    def validate(self):
        """Validate document during save/submit"""
        # Your existing validation code
        self.calculate_total_amount()
        self.remove_duplicate_addons()
    
    def before_submit(self):
        """Prevent submission if status is not Boarded"""
        if self.status != "Boarded":
            frappe.throw(
                msg=f"Cannot submit Airplane Ticket {self.name}. Passenger status must be 'Boarded' before submission.",
                title="Submission Not Allowed"
            )
    
    def calculate_total_amount(self):
        """Calculate total amount = flight price + sum of add-on amounts"""
        total = frappe.utils.flt(self.flight_price, 0)
        
        if self.add_ons:
            for addon in self.add_ons:
                total += frappe.utils.flt(addon.amount, 0)
        
        self.total_amount = total
    
    def remove_duplicate_addons(self):
        """Remove duplicate add-on items"""
        if not self.add_ons:
            return
        
        seen_items = set()
        unique_addons = []
        
        for addon in self.add_ons:
            if addon.item not in seen_items:
                seen_items.add(addon.item)
                unique_addons.append(addon)
        
        if len(unique_addons) != len(self.add_ons):
            self.add_ons = []
            for addon in unique_addons:
                self.append('add_ons', addon)
            
            frappe.msgprint("Duplicate add-ons have been removed automatically.")
          
    # Checking Ticket Seat Capacity Limit      
    def validate(self):
        """Validate that the flight doesn't exceed airplane capacity"""
        self.validate_flight_capacity()
    
    def validate_flight_capacity(self):
        """Check if adding this ticket would exceed the airplane's capacity"""
        if not self.flight:
            return
        
        # Get airplane details from the flight
        flight_doc = frappe.get_doc("Flight", self.flight)
        if not flight_doc.airplane:
            return
            
        # Get airplane capacity
        airplane_capacity = frappe.db.get_value("Airplane", flight_doc.airplane, "capacity")
        
        if not airplane_capacity:
            return
        
        # Count existing tickets for this flight
        existing_tickets_count = frappe.db.count("Airplane Ticket", {
            "flight": self.flight,
            "docstatus": ["!=", 2]  # Exclude cancelled tickets
        })
        
        # For updates, exclude current ticket from count
        if not self.is_new():
            existing_tickets_count -= 1
        
        # Check if capacity would be exceeded
        if existing_tickets_count >= airplane_capacity:
            frappe.throw(
                msg=f"Cannot create ticket. Flight {self.flight} is at full capacity. "
                    f"Airplane capacity: {airplane_capacity}, Current tickets: {existing_tickets_count}",
                title="Flight Capacity Exceeded"
            )