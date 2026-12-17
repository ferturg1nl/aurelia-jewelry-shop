import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "aurelia.db")


def get_connection():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the tables if they do not exist."""
    conn = get_connection()
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        );
        """
    )
    conn.commit()

    # Add a few sample products if the table is empty.
    count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    if count == 0:
        sample_products = [
            ("Silver Ring", 45.00, "ring"),
            ("Gold Earrings", 120.00, "earring"),
            ("Pearl Necklace", 200.00, "necklace"),
            ("Diamond Bracelet", 350.00, "bracelet"),
        ]
        conn.executemany(
            "INSERT INTO products (name, price, category) VALUES (?, ?, ?)",
            sample_products,
        )
        conn.commit()

    conn.close()
    print("Database ready.")


if __name__ == "__main__":
    init_db()
