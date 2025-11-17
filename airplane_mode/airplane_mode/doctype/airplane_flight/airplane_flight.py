# Copyright (c) 2025, Globizs and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirplaneFlight(Document):
	#pass
    def get_page_info(self):
        """Required method for web views - returns page metadata"""
        airplane_doc = frappe.get_doc('Airplane', self.airplane)
        
        # Set context data that will be available in template
        return {
            "title": f"{airplane_doc.airline} Flight {self.name}",
            "description": f"Flight from {self.source_airport_code} to {self.destination_airport_code}",
            "airline_name": airplane_doc.airline,  # Make airline available in template
        }
        
    def on_submit(self):
        """Set status to Completed after document is submitted"""
        self.db_set('status', 'Completed')
        frappe.msgprint(f"Flight {self.name} status has been updated to Completed")
    
    
    def on_update(self):
        # Check if gate number changed
        before = self.get_doc_before_save()
        if before and self.gate_number != before.gate_number:
          frappe.enqueue(
              method="airplane_mode.airplane_mode.background_job.update_gate_in_tickets",
              queue='long',
              flight_name=self.name,
              new_gate=self.gate_number
            )

    

