#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        # Calculate the total price
        self.total += price * quantity

        # Add each item to the items list
        for i in range(quantity):
            self.items.append(item)

        # Remember this transaction
        self.previous_transactions.append((item, price, quantity))

    def apply_discount(self):
        if self.discount > 0:
            self.total = self.total - (self.total * self.discount / 100)
            print(f"After the discount, the total comes to ${self.total:.0f}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        if self.previous_transactions:
            item, price, quantity = self.previous_transactions.pop()

            # Subtract the transaction amount
            self.total -= price * quantity

            # Remove the items from the list
            for i in range(quantity):
                self.items.remove(item)


# Create a cash register with no discount
# my_register = CashRegister()

# # Add items
# my_register.add_item("Eggs", 0.98)
# my_register.add_item("Bread", 2.50)
# my_register.add_item("Milk", 1.50, 2)

# # Display the items and total
# print("Items:", my_register.items)
# print("Total:", my_register.total)

# # Create another register with a 20% discount
# discount_register = CashRegister(20)

# discount_register.add_item("Laptop", 1000)

# print("\nBefore discount:", discount_register.total)

# discount_register.apply_discount()

# print("After discount:", discount_register.total)

# # Remove the last transaction
# my_register.void_last_transaction()

# print("\nAfter removing last transaction:")
# print("Items:", my_register.items)
# print("Total:", my_register.total)