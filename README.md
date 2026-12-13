# Laundry Service Management System

A small web app for the counter of a laundry shop. Staff enter a customer's order, the app works out the price straight away, and every order is saved with an order number and a status so it can be found and moved on until the customer collects it.

Built with **Python** and **Streamlit** for Software Development Assignment 2.

**Live app:** https://laundry-service-annedamasus.streamlit.app/

> The live app runs on Streamlit Community Cloud. Orders saved there are cleared whenever the app restarts or goes to sleep, so use it for trying the app, not for keeping real orders. If it shows "This app has gone to sleep", click **Yes, get this app back up** and wait a minute.

## What it does

| | Feature |
|---|---|
| FR1 | Choose a service (Wash & Fold per kg, Dry Cleaning per item, Ironing per item) and enter the amount. Amounts outside the allowed range are rejected with a message. |
| FR2 | The price is worked out automatically, with 50% extra for Express service. |
| FR3 | Create an order with the customer's name and phone number. It gets the next order number and the status "Received". |
| FR4 | See all orders in a table and filter them by customer name. |
| FR5 | Move an order to its next status: Received → Washing → Ready → Collected. |

### Prices

| Service | Price | Allowed amount |
|---|---|---|
| Wash & Fold | £2.50 per kg | 0.5 – 20 kg |
| Dry Cleaning | £4.00 per item | 1 – 30 items |
| Ironing | £1.50 per item | 1 – 30 items |
| Express | +50% | |

## How to install and run it

You need **Python 3.10 or newer**.

1. Download the code and go into the folder:
   ```bash
   git clone https://github.com/annedamasus-web/Web-app-assignment.git
   cd Web-app-assignment
   ```
2. Make a virtual environment and turn it on:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   On Windows use `.venv\Scripts\activate` instead.
3. Install Streamlit:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```
   It opens in your web browser at http://localhost:8501.

Orders are saved in `orders.json` in the same folder. The file is made the first time you create an order. If it is deleted, the app starts again with no orders.

## How to test and check the code

```bash
pip install -r requirements-dev.txt
pytest
ruff check .
```

## Files

| File | What it is |
|---|---|
| `app.py` | The two screens (New Order, Orders & Status). Loads and saves `orders.json`. |
| `laundry.py` | The prices and the 3 functions: `calculate_cost()`, `add_order()` and `update_status()`. |
| `requirements.txt` | What the app needs to run (Streamlit). |
| `requirements-dev.txt` | Extra tools for testing (pytest) and checking the code (Ruff). |
