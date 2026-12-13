"""Automated tests for the 3 functions in laundry.py.

Run them from the main folder with:  pytest -v
"""

from laundry import add_order, calculate_cost, update_status

# ---- calculate_cost() ----


def test_price_for_wash_and_fold():
    # FR2: 3 kg x £2.50 = £7.50
    assert calculate_cost("Wash & Fold", 3, False) == (7.5, "")


def test_express_adds_half():
    # FR2: Express adds 50%, so £7.50 becomes £11.25
    assert calculate_cost("Wash & Fold", 3, True) == (11.25, "")


def test_smallest_weight_is_allowed():
    # FR1 boundary: 0.5 kg is the smallest weight allowed
    assert calculate_cost("Wash & Fold", 0.5, False) == (1.25, "")


def test_weight_too_big_is_rejected():
    # FR1 boundary: 20.1 kg is just over the limit
    cost, error_message = calculate_cost("Wash & Fold", 20.1, False)
    assert cost == 0
    assert error_message == "Wash & Fold must be between 0.5 and 20."


def test_text_instead_of_number_is_rejected():
    # FR1 invalid input: the amount is not a number
    assert calculate_cost("Ironing", "abc", False) == (0, "Please enter a number.")


def test_unknown_service_is_rejected():
    # FR1 invalid input: a service that isn't on the price list
    assert calculate_cost("Shoe Repair", 2, False) == (0, "Please choose a service.")


# ---- add_order() ----


def test_add_order_saves_a_new_order():
    # FR3: the order gets number 1, status "Received" and a tidy name
    orders = []
    message = add_order(orders, "  sam lee ", "07700 900123", "Wash & Fold", 3, True)
    assert message == "Order 1 created for Sam Lee – £11.25"
    assert len(orders) == 1
    assert orders[0]["name"] == "Sam Lee"
    assert orders[0]["status"] == "Received"
    assert orders[0]["cost"] == 11.25


def test_add_order_gives_the_next_number():
    # FR3: the second order gets number 2
    orders = []
    add_order(orders, "Sam Lee", "07700 900123", "Ironing", 2, False)
    add_order(orders, "Kim Ross", "07700 900789", "Dry Cleaning", 2, False)
    assert orders[1]["order_number"] == 2


def test_empty_name_is_rejected():
    # FR3 / NFR1: no order is saved without a name
    orders = []
    message = add_order(orders, "   ", "07700 900123", "Ironing", 2, False)
    assert message == "Please enter the customer's name."
    assert len(orders) == 0


def test_phone_with_letters_is_rejected():
    # NFR1: the phone number may only have digits and spaces
    orders = []
    message = add_order(orders, "Sam Lee", "07700 9OO123", "Ironing", 2, False)
    assert message == "Phone number must be 10–11 digits (numbers and spaces only)."
    assert len(orders) == 0


# ---- update_status() ----


def test_status_moves_to_the_next_step():
    # FR5: Received -> Washing
    orders = [{"order_number": 1, "status": "Received"}]
    message = update_status(orders, 1)
    assert message == "Order 1 is now Washing."
    assert orders[0]["status"] == "Washing"


def test_collected_order_stays_collected():
    # FR5 boundary: "Collected" is the last step
    orders = [{"order_number": 1, "status": "Collected"}]
    message = update_status(orders, 1)
    assert message == "Order 1 has already been collected."
    assert orders[0]["status"] == "Collected"


def test_unknown_order_number():
    # FR5 invalid input: there is no order 9
    orders = [{"order_number": 1, "status": "Received"}]
    assert update_status(orders, 9) == "Order not found."


# ---- Added after code review 1 (card 2.4) ----


def test_nan_is_rejected():
    # Review point R1: "nan" is a number to Python but not a real weight
    cost, error_message = calculate_cost("Wash & Fold", "nan", False)
    assert cost == 0
    assert error_message == "Wash & Fold must be between 0.5 and 20."


def test_empty_amount_does_not_crash():
    # Review point R2: an empty amount (None) gives a message, not a crash
    assert calculate_cost("Ironing", None, False) == (0, "Please enter a number.")
    assert update_status([], None) == "Please enter an order number."


def test_half_an_item_is_rejected():
    # Review point R3: you can't iron half a shirt
    cost, error_message = calculate_cost("Ironing", 2.5, False)
    assert cost == 0
    assert error_message == "Number of items must be a whole number."
