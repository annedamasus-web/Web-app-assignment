"""Laundry Service Management System - the screens.

Run it with:  streamlit run app.py

This file shows the two screens (New Order, and Orders & Status).
The real work is done by the 3 functions in laundry.py.
Orders are kept in orders.json so they are still there next time.
"""

import json

import streamlit as st

from laundry import LIMITS, PRICES, add_order, calculate_cost, update_status

ORDERS_FILE = "orders.json"

# ---- Load the saved orders (NFR3) ----
# If the file is missing or damaged, start with an empty list instead of crashing
try:
    with open(ORDERS_FILE, "r") as file:
        orders = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    orders = []

st.set_page_config(page_title="Laundry Service")
st.title("Laundry Service")

# The sidebar lets the user pick one of the two screens
page = st.sidebar.radio("Go to", ["New Order", "Orders & Status"])

if page == "New Order":
    # ---- Screen 1: New Order (FR1, FR2, FR3) ----
    st.header("New Order")

    service = st.selectbox("Service", list(PRICES.keys()))

    # Wash & Fold is priced by weight, the other services by number of items
    smallest, largest = LIMITS[service]
    if service == "Wash & Fold":
        amount = st.number_input("Weight (kg)", value=1.0, step=0.5)
        st.caption(f"{smallest} – {largest} kg")
    else:
        amount = st.number_input("Number of items", value=1, step=1)
        st.caption(f"{smallest} – {largest} items")

    express = st.checkbox("Express service (+50%)")

    # Show the price straight away, or an error if the amount is wrong
    cost, error_message = calculate_cost(service, amount, express)
    if error_message == "":
        st.info(f"Price: £{cost:.2f}")
    else:
        st.error(error_message, icon="✖️")

    # The customer's details go in a form that empties itself after each
    # click, so clicking "Create order" twice can't save the same order twice
    # (defect D01)
    with st.form("customer_details", clear_on_submit=True, border=False):
        name = st.text_input("Customer name")
        phone = st.text_input("Phone number")
        st.caption("Digits and spaces only, 10–11 digits")
        create_clicked = st.form_submit_button("Create order")

    if create_clicked:
        message = add_order(orders, name, phone, service, amount, express)
        # add_order only starts its message with "Order" when it worked
        if message.startswith("Order"):
            with open(ORDERS_FILE, "w") as file:
                json.dump(orders, file, indent=2)
            st.success(message, icon="✔️")
        else:
            st.error(message, icon="✖️")

else:
    # ---- Screen 2: Orders & Status (FR4, FR5) ----
    st.header("Orders & Status")

    filter_text = st.text_input("Filter by customer name")

    # Keep a space here for the table. It is filled in at the end, after any
    # status change, so the table always shows the newest status.
    table_area = st.container()

    st.subheader("Update status")
    order_number = st.number_input("Order number", min_value=1, step=1)

    if st.button("Move to next status"):
        message = update_status(orders, order_number)
        if "is now" in message:
            with open(ORDERS_FILE, "w") as file:
                json.dump(orders, file, indent=2)
            st.success(message, icon="✔️")
        elif "already" in message:
            st.warning(message, icon="⚠️")
        else:
            st.error(message, icon="✖️")

    # Build the rows for the table, keeping only names that match the filter
    rows = []
    for order in orders:
        if filter_text.strip().lower() in order["name"].lower():
            if order["service"] == "Wash & Fold":
                weight = order["amount"]
                # Show 3.0 as "3 kg" but keep 2.5 as "2.5 kg" (defect D02)
                if weight == int(weight):
                    weight = int(weight)
                amount_text = f"{weight} kg"
            else:
                amount_text = str(int(order["amount"]))
            if order["express"]:
                express_text = "Yes"
            else:
                express_text = "No"
            rows.append(
                {
                    "Order No": order["order_number"],
                    "Customer": order["name"],
                    "Phone": order["phone"],
                    "Service": order["service"],
                    "Amount": amount_text,
                    "Express": express_text,
                    "Price": f"£{order['cost']:.2f}",
                    "Status": order["status"],
                }
            )

    with table_area:
        if len(orders) == 0:
            st.caption("No orders yet.")
        elif len(rows) == 0:
            st.caption("No orders match that name.")
        else:
            st.dataframe(rows, hide_index=True)
