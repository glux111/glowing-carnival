"""Заполнение базы демонстрационными данными."""
from db_init import get_connection

def seed():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.executemany("INSERT INTO roles(role_name) VALUES (?)",
                        [("administrator",), ("manager",), ("customer",)])
        cur.executemany(
            "INSERT INTO users(last_name, first_name, middle_name, login, role_id) VALUES (?, ?, ?, ?, ?)",
            [("Иванов", "Иван", "Иванович", "admin", 1),
             ("Петров", "Пётр", "Петрович", "manager", 2),
             ("Сидорова", "Анна", None, "user", 3)]
        )
        products = [
            ("Runner", "кроссовки", "SportLine", "Повседневная модель", "images/runner.jpg", 5990.0),
            ("Classic", "туфли", "Elegance", "Классическая модель", "images/classic.jpg", 7990.0),
            ("Boots", "ботинки", "North", "Демисезонная модель", "images/boots.jpg", 8990.0),
            ("Sandals", "сандалии", "Summer", "Летняя модель", "images/sandals.jpg", 2990.0),
            ("Sneaker", "кеды", "Street", "Городская модель", "images/sneaker.jpg", 4590.0),
        ]
        cur.executemany(
            "INSERT INTO products(product_name, category, brand, description, image_path, price) VALUES (?, ?, ?, ?, ?, ?)",
            products
        )
        cur.executemany("INSERT INTO sizes(size_value) VALUES (?)",
                        [(36,), (37,), (38,), (39,), (40,)])
        cur.executemany(
            "INSERT INTO stock_items(product_id, size_id, quantity_available) VALUES (?, ?, ?)",
            [(1, 1, 5), (1, 3, 12), (2, 2, 4), (3, 4, 7), (4, 5, 9)]
        )
        cur.execute("INSERT INTO orders(user_id, status) VALUES (3, 'new')")
        cur.execute("INSERT INTO order_items(order_id, stock_item_id, quantity, price) VALUES (1, 2, 2, 5990)")
        conn.commit()
        print("Тестовые данные добавлены.")
    finally:
        conn.close()

if __name__ == "__main__":
    seed()
