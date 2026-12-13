# Laundry Service Management System

A small web app for the counter of a laundry shop. Staff enter a customer's order, the app works out the price straight away, and every order is saved with an order number and a status so it can be found and moved on until the customer collects it.

Built with **Python** and **Streamlit** for Software Development Assignment 2.

**Live app:** https://laundry-service-annedamasus.streamlit.app/

> The live app runs on Streamlit Community Cloud. Orders saved there are cleared whenever the app restarts or goes to sleep, so use it for trying the app, not for keeping real orders. If it shows "This app has gone to sleep", click **Yes, get this app back up** and wait a minute.

## Why

Many small laundry shops still use paper tickets. Prices are worked out by hand, tickets get lost, and it's hard to answer "is my washing ready?". This app gives the counter staff the right price before the order is made, and one list of every order and where it is.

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
| Dry Cleaning | £4.00 per item | 1 – 30 whole items |
| Ironing | £1.50 per item | 1 – 30 whole items |
| Express | +50% | |

Example: 3 kg Wash & Fold with Express = 3 × £2.50 = £7.50, + 50% = **£11.25**.

## Screenshots

| New Order | Orders & Status |
|---|---|
| ![New Order screen with a price of £11.25 and the message "Order 1 created"](screenshots/new-order.jpg) | ![Orders & Status screen with one order moved to Washing](screenshots/orders-and-status.jpg) |

## How to use it

Use the sidebar on the left to switch between the two screens. On a phone, open it with the **»** button at the top left.

**New Order**
1. Choose the **Service**.
2. Enter the **Weight (kg)** or **Number of items**, and tick **Express service** if the customer wants it.
3. Check the **Price** in the blue box. If the amount isn't allowed, a red message says why.
4. Type the **Customer name** and **Phone number** (10–11 digits, spaces allowed) and click **Create order**.
5. A green message shows the new order number and price. The name and phone boxes then empty, ready for the next customer.

**Orders & Status**
1. The table lists every order. Type in **Filter by customer name** to show only that customer's orders.
2. To move an order on, enter its **Order number** and click **Move to next status**. A collected order can't be moved any further.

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

Orders are saved in `orders.json` in the same folder. The file is made the first time you create an order. If it is missing or damaged, the app starts with no orders instead of crashing.

## How to test and check the code

```bash
pip install -r requirements-dev.txt
pytest -v
ruff check .
ruff format --check .
```

There are **16 automated tests** in `tests/test_laundry.py`, covering normal, boundary and invalid input for all three functions (for example: Express adds 50%, 0.5 kg is allowed but 20.1 kg isn't, an empty name is rejected, a collected order stays collected). All 16 pass, and Ruff reports no problems.

## How the code is organised

The app has three simple layers:

| Layer | File | What it does |
|---|---|---|
| Screens | `app.py` | Shows the two screens with Streamlit, calls the functions, and loads and saves `orders.json` |
| Logic | `laundry.py` | The prices and limits, and three functions: `calculate_cost()`, `add_order()` and `update_status()` |
| Data | `orders.json` | The saved orders (not uploaded to GitHub) |

Keeping the logic in `laundry.py`, with no Streamlit code in it, means the three functions can be tested on their own with pytest.

## Files

| File | What it is |
|---|---|
| `app.py` | The two screens (New Order, Orders & Status) |
| `laundry.py` | The prices and the 3 functions |
| `tests/test_laundry.py` | The 16 pytest tests |
| `pytest.ini` | Lets pytest find `laundry.py` |
| `requirements.txt` | What the app needs to run (Streamlit) |
| `requirements-dev.txt` | Extra tools for testing (pytest) and checking the code (Ruff) |
| `screenshots/` | The pictures in this README |

## Known limitations

- On Streamlit Community Cloud, saved orders are cleared when the app restarts or sleeps. A hosted database would fix this.
- There are no staff logins, so anyone with the link can add or change orders.
- Orders can't be edited or deleted once they are created.
- After a wrong name or phone number, the form empties and both have to be typed again.

## How it was built

- Planned and tracked on a public Kanban board: https://github.com/users/annedamasus-web/projects/1
- Built in three short sprints (set-up and design, build, then test and deploy), working in an Agile (Scrum-lite) way.
- From Sprint 1 card 1.5 on, each card was built on its own feature branch and merged into `main` with a pull request.
- Every merge into `main` re-deploys the live app automatically.
