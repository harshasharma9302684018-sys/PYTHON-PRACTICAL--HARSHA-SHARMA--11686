
# Name: Harsha Sharma
# Roll No: RU-25-11686
# Unit: 2
# Question: 2.1
# Retail Inventory and Billing System

import math
from datetime import datetime

from billing_utils import calculate_bill

# Store inventory using nested dictionaries
inventory = {
    "P101": {
        "name": "Keyboard",
        "price": 900,
        "stock": 10,
        "category": "Electronics"
    },

    "P102": {
        "name": "Mouse",
        "price": 500,
        "stock": 15,
        "category": "Electronics"
    },

    "P103": {
        "name": "Notebook",
        "price": 250,
        "stock": 20,
        "category": "Stationery"
    },

    "P104": {
        "name": "Backpack",
        "price": 1800,
        "stock": 8,
        "category": "Bags"
    },

    "P105": {
        "name": "Pen Set",
        "price": 120,
        "stock": 30,
        "category": "Stationery"
    }
}

# Promotional categories stored in a set
promo_categories = {"Electronics", "Bags"}

# Cart stored as a list
cart = []

print("========== WELCOME TO OUR STORE ==========")

while True:

    print("\n---------- PRODUCT INVENTORY ----------")

    for code, item in inventory.items():
        print(
            code, "|",
            item["name"], "|",
            "Price: Rs.", item["price"], "|",
            "Stock:", item["stock"]
        )

    code = input("\nEnter product code (or DONE to finish): ").upper()

    if code == "DONE":
        break

    if code not in inventory:
        print("Invalid product code!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

        if quantity > inventory[code]["stock"]:
            print("Insufficient stock!")
            continue

    except ValueError:
        print("Please enter a valid numeric quantity!")
        continue

    # Add product to cart
    cart.append({
        "code": code,
        "quantity": quantity
    })

    # Update inventory stock
    inventory[code]["stock"] -= quantity

    print("Product added to cart successfully!")

# Generate invoice
if cart:

    result = calculate_bill(
        cart,
        inventory,
        promo_categories
    )

    (
        subtotal,
        discount,
        promo_discount,
        gst,
        grand_total,
        purchased_categories,
        eligible_categories
    ) = result

    # Timestamp
    current_time = datetime.now()

    print("\n")
    print("=" * 45)
    print("              STORE INVOICE")
    print("=" * 45)

    print("Date:", current_time.strftime("%d-%m-%Y"))
    print("Time:", current_time.strftime("%I:%M:%S %p"))

    print("-" * 45)
    print("Product          Qty       Price")
    print("-" * 45)

    # Display cart details
    for item in cart:

        code = item["code"]
        quantity = item["quantity"]

        product = inventory[code]

        total_price = product["price"] * quantity

        print(
            f"{product['name']:<16}"
            f"{quantity:<10}"
            f"Rs. {total_price:.2f}"
        )

    print("-" * 45)

    print("Purchased Categories:", purchased_categories)
    print("Promotional Categories:", eligible_categories)

    print("-" * 45)

    print(f"Subtotal:          Rs. {subtotal:.2f}")
    print(f"Tiered Discount:   Rs. {discount:.2f}")
    print(f"Promo Discount:    Rs. {promo_discount:.2f}")
    print(f"GST (18%):         Rs. {gst:.2f}")

    print("-" * 45)

    print(f"GRAND TOTAL:       Rs. {grand_total:.2f}")

    print("=" * 45)
    print("       THANK YOU FOR SHOPPING!")
    print("=" * 45)

else:

    print("\nYour shopping cart is empty.")
