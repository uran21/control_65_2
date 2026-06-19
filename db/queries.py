create_products_table = """
    CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT NOT NULL,
    completed INTEGER DEFAULT 0
    );
"""

insert_product = 'INSERT INTO products (product) VALUES (?)'

select_products = "SELECT id, product, completed FROM products"
select_products_completed = "SELECT id, product, completed FROM products WHERE completed = 1"
select_products_uncompleted = "SELECT id, product, completed FROM products WHERE completed = 0"

update_product = 'UPDATE products SET product = ? WHERE id = ?'

delete_product = 'DELETE FROM products WHERE id = ?'