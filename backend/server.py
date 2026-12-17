from flask import Flask, jsonify, request
import sqlite3

import database

app = Flask(__name__)


@app.route("/products", methods=["GET"])
def list_products():
    """Return all products."""
    conn = database.get_connection()
    rows = conn.execute("SELECT * FROM products").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    """Return one product by id."""
    conn = database.get_connection()
    row = conn.execute(
        "SELECT * FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    conn.close()
    if row is None:
        return jsonify({"error": "product not found"}), 404
    return jsonify(dict(row))


@app.route("/register", methods=["POST"])
def register():
    """Create a new user."""
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "name and email are required"}), 400

    conn = database.get_connection()
    try:
        conn.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)", (name, email)
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "email already used"}), 400
    finally:
        conn.close()
    return jsonify({"message": "user created"}), 201


@app.route("/orders", methods=["POST"])
def create_order():
    """Create a new order: who bought what and how many."""
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)
    if not user_id or not product_id:
        return jsonify({"error": "user_id and product_id are required"}), 400

    conn = database.get_connection()
    conn.execute(
        "INSERT INTO orders (user_id, product_id, quantity) VALUES (?, ?, ?)",
        (user_id, product_id, quantity),
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "order created"}), 201


@app.route("/orders/<int:user_id>", methods=["GET"])
def user_orders(user_id):
    """Return all orders for one user."""
    conn = database.get_connection()
    rows = conn.execute(
        """
        SELECT orders.id, products.name, orders.quantity
        FROM orders
        JOIN products ON orders.product_id = products.id
        WHERE orders.user_id = ?
        """,
        (user_id,),
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    database.init_db()
    app.run(debug=True)
