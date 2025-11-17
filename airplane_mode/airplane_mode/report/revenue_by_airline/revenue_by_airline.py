# Copyright (c) 2025, Globizs and contributors
# For license information, please see license.txt

# import frappe


#def execute(filters=None):
	#columns, data = [], []
	#return columns, data
import frappe
from frappe import _

def execute(filters=None):
    """Main entry point for Revenue By Airline report"""
    columns = get_columns()
    data = get_data(filters)
    chart = get_chart_data(data)
    report_summary = get_report_summary(data)
    
    return columns, data, None, chart, report_summary

def get_columns():
    """Define report columns"""
    return [
        {
            "label": _("Airline"),
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 200
        },
        {
            "label": _("Revenue"),
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150
        }
    ]

def get_data(filters):
    """Fetch revenue data using frappe.get_all (not raw SQL)"""
    
    # Get all airlines first (to include those with 0 revenue)
    all_airlines = frappe.get_all("Airline", 
                                 fields=["name", "name"],
                                 order_by="name")
    
    # Get submitted tickets with revenue using get_all
    tickets_data = frappe.get_all("Airplane Ticket",
                                 fields=["flight", "total_amount"],
                                 filters={"docstatus": 1})  # Only submitted tickets
    
    # Get flight-airline mapping
    airline_revenue = {}
    
    for ticket in tickets_data:
        if ticket.flight and ticket.total_amount:
            # Get airline from flight using get_value
            flight_airline = frappe.db.get_value("Flight", ticket.flight, "airline")
            if flight_airline:
                if flight_airline not in airline_revenue:
                    airline_revenue[flight_airline] = 0
                airline_revenue[flight_airline] += ticket.total_amount
    
    # Build final data including airlines with 0 revenue
    data = []
    for airline in all_airlines:
        revenue = airline_revenue.get(airline.name, 0)
        data.append({
            "airline": airline.name,
            "revenue": revenue
        })
    
    # Sort by revenue descending, then by airline name
    data.sort(key=lambda x: (-x["revenue"], x["airline"]))
    
    return data

def get_chart_data(data):
    """Generate donut chart configuration"""
    
    # Filter out airlines with 0 revenue for cleaner chart
    chart_data = [row for row in data if row["revenue"] > 0]
    
    if not chart_data:
        return None
    
    chart = {
        "data": {
            "labels": [row["airline"] for row in chart_data],
            "datasets": [{
                "values": [row["revenue"] for row in chart_data]
            }]
        },
        "type": "donut",
        "height": 300,
        "colors": ["#ff7f50", "#87ceeb", "#90ee90", "#ffd700", "#dda0dd", "#98fb98"]
    }
    
    return chart

def get_report_summary(data):
    """Generate report summary with total revenue"""
    
    total_revenue = sum(row["revenue"] for row in data)
    
    summary = [
        {
            "value": total_revenue,
            "label": _("Total Revenue"),
            "datatype": "Currency",
            "currency": frappe.defaults.get_user_default("currency")
        }
    ]
    
    return summary
