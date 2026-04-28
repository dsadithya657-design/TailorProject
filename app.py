from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

# Database
def init_db():
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            billNumber TEXT,
            customerName TEXT,
            phoneNumber TEXT,
            deliveryAddress TEXT,
            deliveryDate TEXT,
            clothType TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Home page
@app.route("/")
def index():
    with open(os.path.join(os.path.dirname(__file__), "index.html")) as f:
        return f.read()

# Add Order
@app.route('/add_order', methods=['POST'])
def add_order():
    data = request.json
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO orders 
        (billNumber, customerName, phoneNumber, deliveryAddress, deliveryDate, clothType, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get('billNumber'),
        data.get('customerName'),
        data.get('phoneNumber'),
        data.get('deliveryAddress'),
        data.get('deliveryDate'),
        data.get('clothType'),
        data.get('status', 'Pending')
    ))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Order added'})

# Get Orders
@app.route('/get_orders')
def get_orders():
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute('SELECT * FROM orders ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()

    return jsonify([{
        'id': r[0],
        'billNumber': r[1],
        'customerName': r[2],
        'phoneNumber': r[3],
        'deliveryAddress': r[4],
        'deliveryDate': r[5],
        'clothType': r[6],
        'status': r[7]
    } for r in rows])

# Run server
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
