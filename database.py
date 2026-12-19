import sqlite3


class Database:
    """Handles database storage for eyewear inventory."""

    def __init__(self):
        self.connection = sqlite3.connect("inventory.db")
        self.create_table()

    def create_table(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL
            )
        """)
        self.connection.commit()

    def add_product(self, product):
        self.connection.execute("""
            INSERT INTO products
            (product_id, name, category, price, quantity)
            VALUES (?, ?, ?, ?, ?)
        """, (
            product.product_id,
            product.name,
            product.category,
            product.price,
            product.quantity
        ))
        self.connection.commit()

    def get_all_products(self):
        cursor = self.connection.execute("""
            SELECT product_id, name, category, price, quantity
            FROM products
        """)
        return cursor.fetchall()

    def update_product(self, product):
        self.connection.execute("""
            UPDATE products
            SET price = ?, quantity = ?
            WHERE product_id = ?
        """, (
            product.price,
            product.quantity,
            product.product_id
        ))
        self.connection.commit()

    def remove_product(self, product_id):
        self.connection.execute(
            "DELETE FROM products WHERE product_id = ?",
            (product_id,)
        )
        self.connection.commit()

    def close(self):
        self.connection.close()
