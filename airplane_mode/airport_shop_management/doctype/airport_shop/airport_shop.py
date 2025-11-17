# Copyright (c) 2025, Globizs and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from frappe.website.website_generator import WebsiteGenerator

class AirportShop(WebsiteGenerator):
  pass
  
@frappe.whitelist()
@frappe.validate_and_sanitize_search_inputs  
def shop_type_query(doctype, txt, searchfield, start, page_len, filters):
    """
    Custom query for Shop Type link field
    Shows enabled or all shop types based on show_disabled_shop checkbox
    """
    
    # Get the show_disabled_shop value from filters
    show_disabled = filters.get('show_disabled_types', 0)
    
    conditions = ""
    
    # If show_disabled_shop is not checked, filter only enabled shop types
    if not show_disabled:
        conditions = "AND `tabShop Type`.enabled = 1"
    # If checked, show all shop types (no additional condition needed)
    
    return frappe.db.sql("""
        SELECT `tabShop Type`.name, `tabShop Type`.enabled
        FROM `tabShop Type`
        WHERE `tabShop Type`.name LIKE %(txt)s
            {conditions}
        ORDER BY
            IF(LOCATE(%(_txt)s, `tabShop Type`.name), LOCATE(%(_txt)s, `tabShop Type`.name), 99999),
            `tabShop Type`.name
        LIMIT %(start)s, %(page_len)s
    """.format(conditions=conditions), {
        'txt': '%' + txt + '%',
        '_txt': txt.replace('%', ''),
        'start': start,
        'page_len': page_len
    }) 
  

 

