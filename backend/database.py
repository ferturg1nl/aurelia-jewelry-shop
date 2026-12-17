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

    # Add all 18 products from the site catalogue if the table is empty.
    count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    if count == 0:
        sample_products = [
            ("Emerald Garden", 74900.00, "ring"),
            ("Rose Chain", 38500.00, "ring"),
            ("Sapphire Night", 86000.00, "ring"),
            ("Eternity", 61400.00, "ring"),
            ("Monolith", 54000.00, "ring"),
            ("Pearl Dawn", 42300.00, "earring"),
            ("Ray of Light", 47900.00, "earring"),
            ("Golden Arc", 33800.00, "earring"),
            ("Northern Lights", 68500.00, "earring"),
            ("Forest Whisper", 79900.00, "earring"),
            ("Crystal Drop", 58900.00, "necklace"),
            ("Pearl Strand", 49500.00, "necklace"),
            ("Moonstone", 44200.00, "necklace"),
            ("Scarlet Note", 72000.00, "necklace"),
            ("Pearl Frost", 35900.00, "bracelet"),
            ("Spiral", 89000.00, "bracelet"),
            ("Link", 96000.00, "bracelet"),
            ("Polaris", 112000.00, "bracelet"),
        ]
        conn.executemany(
            "INSERT INTO products (name, price, category) VALUES (?, ?, ?)",
            sample_products,
        )
        conn.commit()

    # Add a few sample users if the table is empty.
    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if count == 0:
        sample_users = [
            ("Anna Petrova", "anna@example.com"),
            ("Ivan Smirnov", "ivan@example.com"),
        ]
        conn.executemany(
            "INSERT INTO users (name, email) VALUES (?, ?)", sample_users
        )
        conn.commit()

    # Add sample orders if the table is empty.
    count = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    if count == 0:
        sample_orders = [
            (1, 1, 1),   # Anna bought Emerald Garden
            (1, 11, 1),  # Anna bought Crystal Drop
            (2, 6, 2),   # Ivan bought 2 Pearl Dawn
        ]
        conn.executemany(
            "INSERT INTO orders (user_id, product_id, quantity) VALUES (?, ?, ?)",
            sample_orders,
        )
        conn.commit()

    conn.close()
    print("Database ready.")


if __name__ == "__main__":
    init_db()
