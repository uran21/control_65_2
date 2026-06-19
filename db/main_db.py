import sqlite3

DB_PATH = 'db/shopping.db'


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                product   TEXT    NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
        ''')


def add_product(product: str) -> int:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            'INSERT INTO products (product) VALUES (?)',
            (product,)
        )
        return cursor.lastrowid


def get_products(filter_type: str = 'all'):
    with sqlite3.connect(DB_PATH) as conn:
        if filter_type == 'completed':
            rows = conn.execute(
                'SELECT id, product, completed FROM products WHERE completed = 1'
            ).fetchall()
        elif filter_type == 'uncompleted':
            rows = conn.execute(
                'SELECT id, product, completed FROM products WHERE completed = 0'
            ).fetchall()
        else:
            rows = conn.execute(
                'SELECT id, product, completed FROM products'
            ).fetchall()
        return rows


def update_product(product_id: int, new_product: str = None, completed: int = None):
    with sqlite3.connect(DB_PATH) as conn:
        if new_product is not None:
            conn.execute('UPDATE products SET product = ? WHERE id = ?', (new_product, product_id))
        if completed is not None:
            conn.execute('UPDATE products SET completed = ? WHERE id = ?', (completed, product_id))


def delete_product(product_id: int):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('DELETE FROM products WHERE id = ?', (product_id,))