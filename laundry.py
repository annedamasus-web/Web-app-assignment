"""Laundry Service Management System - the logic.

This file holds the prices and the functions that do the real work.
app.py (the screens) calls these functions.
"""

# Price for each service (per kg for Wash & Fold, per item for the others)
PRICES = {"Wash & Fold": 2.50, "Dry Cleaning": 4.00, "Ironing": 1.50}

# Smallest and largest amount allowed for each service (a tuple of 2 numbers)
LIMITS = {"Wash & Fold": (0.5, 20), "Dry Cleaning": (1, 30), "Ironing": (1, 30)}

# The order goes through these steps, one after the other
STATUSES = ["Received", "Washing", "Ready", "Collected"]

# Express service costs 50% more
EXPRESS_EXTRA = 1.5


def calculate_cost(service, amount, express):
    """Work out the price of an order (FR1 and FR2).

    service is the name of the service, amount is the weight or number of
    items, and express is True or False.
    Gives back (cost, error_message). error_message is "" if the input is fine.
    """
    # The amount might arrive as text, so turn it into a number first
    try:
        amount = float(amount)
    except ValueError:
        return 0, "Please enter a number."

    if service not in PRICES:
        return 0, "Please choose a service."

    # Unpack the tuple into two variables
    smallest, largest = LIMITS[service]
    if amount < smallest or amount > largest:
        return 0, f"{service} must be between {smallest} and {largest}."

    cost = PRICES[service] * amount
    if express:
        cost = cost * EXPRESS_EXTRA

    return round(cost, 2), ""
