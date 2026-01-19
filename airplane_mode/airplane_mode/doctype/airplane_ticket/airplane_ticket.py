# Copyright (c) 2025, Elga Intelligence and contributors
# For license information, please see license.txt

import random
import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):
	def before_insert(self):
		self.seat = str(self.get_random_integer()) + self.get_random_alphabet()

	def before_save(self):
		self.amount = self.flight_price + sum(i.amount for i in self.add_ons)
    
	def validate(self):
        # Logic to remove duplites from the child table
		seen_items = set ()
		new_items = []
		for item in self.add_ons:
			# Check for duplicates
			if item.item in seen_items:
				frappe.msgprint("Duplicate item found. " \
				"Removing duplicate entry,", 
					title="Duplicate Warning", indicator="orange")
			else:
				seen_items.add(item.item)
				new_items.append(item)
		self.add_ons = new_items

	def before_submit(self):
		if self.status != "Boarded":
			frappe.throw("Airplane Ticket cannot be submitted unless " \
			"the status is 'Boarded'.")


	def get_random_integer(self):
		# Return random integers 
		return random.randrange(300)
	
	def get_random_alphabet(self):
		# Return a single random alphabet character (A-E)
		return random.choice(['A', 'B', 'C', 'D', 'E'])
