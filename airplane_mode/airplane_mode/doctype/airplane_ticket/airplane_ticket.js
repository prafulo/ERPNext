// Copyright (c) 2025, Globizs and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airplane Ticket", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on('Airplane Ticket', {
    refresh: function(frm) {
        frm.add_custom_button(__('Select Seat'), function() {
            let seat_dialog = new frappe.ui.Dialog({
                title: __('Select Seat Number'),
                fields: [
                    {
                        label: __('Seat Number'),
                        fieldname: 'seat_number',
                        fieldtype: 'Data',
                        reqd: 1,
                        placeholder: __('e.g., 12A, 15B, 22C')
                    }
                ],
                primary_action_label: __('Set Seat'),
                primary_action(values) {
                    // Optional: Validate seat format (number + letter)
                    let seat_pattern = /^\d+[A-F]$/i;
                    if (!seat_pattern.test(values.seat_number)) {
                        frappe.msgprint({
                            title: __('Invalid Seat Format'),
                            message: __('Please enter a valid seat number (e.g., 12A, 15B)'),
                            indicator: 'red'
                        });
                        return;
                    }
                    
                    frm.set_value('seat', values.seat_number.toUpperCase());
                    frappe.show_alert({
                        message: __('Seat {0} assigned successfully!', [values.seat_number.toUpperCase()]),
                        indicator: 'green'
                    }, 3);
                    seat_dialog.hide();
                }
            });
            
            if (frm.doc.seat) {
                seat_dialog.set_value('seat_number', frm.doc.seat);
            }
            
            seat_dialog.show();
        }, __('Actions'));
    }
});



