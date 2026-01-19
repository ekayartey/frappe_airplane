# Copyright (c) 2025, Elga Intelligence and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirplaneFlight(Document):
    def on_submit(self):
        if self.status != 'Completed':
            self.status = 'Compeleted'
            frappe.msgprint("Airplane Flight status set to Completed after submission.")
        
	