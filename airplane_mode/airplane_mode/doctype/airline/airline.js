// Copyright (c) 2025, Globizs and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airline", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on('Airline', {
    refresh: function(frm) {
        if (frm.doc.website && frm.doc.website.startsWith('http')) {
            frm.add_web_link(frm.doc.website, __("Visit Official Website"));
        }
    },
    
    website: function(frm) {
        // Auto-prepend https:// if missing
        if (frm.doc.website && !frm.doc.website.startsWith('http')) {
            frm.set_value('website', 'https://' + frm.doc.website);
        }
        frm.trigger('refresh');
    }
});

