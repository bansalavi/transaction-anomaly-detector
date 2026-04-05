# Transaction Anomaly Detector

A lightweight Flask-based REST API that logs financial transactions, detects anomalies using rule-based logic, and displays flagged entries on an HTML frontend.

## What it does

- Accepts transactions (amount, category, date) via POST request and stores them in SQLite
- Compares each transaction against the average spend for its category
- Flags any transaction exceeding 2x the category average as an anomaly
- Displays flagged transactions in a minimal HTML frontend

## Tech Stack

- Python, Flask, SQLite
- HTML/CSS (frontend)
- Git

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/transaction` | Add a new transaction |
| GET | `/transactions` | Get all transactions |
| GET | `/flag` | Get flagged anomalies |

## Run Locally

1. Clone the repo
2. Install dependencies: `pip install flask`
3. Initialize the database: `python init_db.py`
4. Run the app: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser