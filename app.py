from flask import Flask, request, jsonify, render_template
from database import get_db, init_db

app = Flask(__name__)

# Initialize DB on startup
init_db()

# Add a transaction
@app.route('/transaction', methods=['POST'])
def add_transaction():
    data = request.get_json()
    amount = data.get('amount')
    category = data.get('category')
    date = data.get('date')

    if not amount or not category or not date:
        return jsonify({'error': 'amount, category and date are required'}), 400

    conn = get_db()
    conn.execute(
        'INSERT INTO transactions (amount, category, date) VALUES (?, ?, ?)',
        (amount, category, date)
    )
    conn.commit()
    conn.close()

    return jsonify({'message': 'Transaction added successfully'}), 201

# Get all transactions
@app.route('/transactions', methods=['GET'])
def get_transactions():
    conn = get_db()
    rows = conn.execute('SELECT * FROM transactions').fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# Flag anomalies
@app.route('/flag', methods=['GET'])
def flag_anomalies():
    conn = get_db()
    rows = conn.execute('SELECT * FROM transactions').fetchall()
    conn.close()

    transactions = [dict(row) for row in rows]

    # Calculate average per category
    category_totals = {}
    category_counts = {}
    for t in transactions:
        cat = t['category']
        category_totals[cat] = category_totals.get(cat, 0) + t['amount']
        category_counts[cat] = category_counts.get(cat, 0) + 1

    category_avg = {
        cat: category_totals[cat] / category_counts[cat]
        for cat in category_totals
    }

    # Flag transactions exceeding 2x category average
    flagged = [
        t for t in transactions
        if t['amount'] > 2 * category_avg[t['category']]
    ]

    return jsonify(flagged)

# Frontend
@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)