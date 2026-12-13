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
    # The amount might arrive as text (or be empty), so turn it into a number
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return 0, "Please enter a number."

    if service not in PRICES:
        return 0, "Please choose a service."

    # Unpack the tuple into two variables
    smallest, largest = LIMITS[service]
    # Written with "not" so that odd values like "nan" are rejected too
    if not smallest <= amount <= largest:
        return 0, f"{service} must be between {smallest} and {largest}."

    # Dry Cleaning and Ironing are counted in whole items, not halves
    if service != "Wash & Fold" and amount != int(amount):
        return 0, "Number of items must be a whole number."

    cost = PRICES[service] * amount
    if express:
        cost = cost * EXPRESS_EXTRA

    return round(cost, 2), ""


def add_order(orders, name, phone, service, amount, express):
    """Check the customer's details and add a new order to the list (FR3).

    orders is the list of all orders. The other values come from the form.
    Gives back a message saying what happened.
    """
    # Tidy the name: remove spaces at the ends and use capital letters
    name = name.strip().title()
    if name == "":
        return "Please enter the customer's name."

    # Check every character of the phone number and count the digits
    phone_error = "Phone number must be 10–11 digits (numbers and spaces only)."
    phone = phone.strip()
    digit_count = 0
    for character in phone:
        if character.isdigit():
            digit_count = digit_count + 1
        elif character != " ":
            return phone_error
    if digit_count < 10 or digit_count > 11:
        return phone_error

    cost, error_message = calculate_cost(service, amount, express)
    if error_message != "":
        return error_message

    # Orders are never deleted, so the next number is one more than the count
    order_number = len(orders) + 1
    order = {
        "order_number": order_number,
        "name": name,
        "phone": phone,
        "service": service,
        "amount": float(amount),
        "express": express,
        "cost": cost,
        "status": "Received",
    }
    orders.append(order)

    return f"Order {order_number} created for {name} – £{cost:.2f}"


def update_status(orders, order_number):
    """Move an order on to its next status (FR5).

    Received -> Washing -> Ready -> Collected.
    Gives back a message saying what happened.
    """
    # The order number might arrive as text (or be empty), so turn it into
    # a whole number
    try:
        order_number = int(order_number)
    except (ValueError, TypeError):
        return "Please enter an order number."

    # Look through the list one order at a time until we find it
    i = 0
    while i < len(orders):
        order = orders[i]
        if order["order_number"] == order_number:
            if order["status"] == "Collected":
                return f"Order {order_number} has already been collected."
            else:
                # Find where the order is in the list of steps, then go one on
                position = STATUSES.index(order["status"])
                order["status"] = STATUSES[position + 1]
                return f"Order {order_number} is now {order['status']}."
        i = i + 1

    return "Order not found."
