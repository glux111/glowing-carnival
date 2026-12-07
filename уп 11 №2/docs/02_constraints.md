# Ограничения — работа №2

| Таблица | Поле | Ограничение | Назначение |
|---|---|---|---|
| roles | role_name | NOT NULL, UNIQUE | Роль обязательна и уникальна |
| users | last_name, first_name, login, role_id | NOT NULL | Обязательные данные пользователя |
| users | login | UNIQUE | Нельзя повторять логин |
| users | role_id | FOREIGN KEY, RESTRICT | Роль должна существовать |
| products | product_name, price | NOT NULL | Название и цена обязательны |
| products | price | CHECK (price > 0) | Цена положительная |
| sizes | size_value | NOT NULL, UNIQUE | Размер обязателен и уникален |
| stock_items | product_id, size_id | FOREIGN KEY, RESTRICT | Товар и размер должны существовать |
| stock_items | quantity_available | DEFAULT 0, CHECK >= 0 | Остаток неотрицательный |
| orders | user_id | FOREIGN KEY, RESTRICT | Клиент должен существовать |
| orders | order_date | DEFAULT CURRENT_DATE | Дата по умолчанию |
| order_items | order_id | FOREIGN KEY, CASCADE | Состав удаляется вместе с заказом |
| order_items | stock_item_id | FOREIGN KEY, RESTRICT | Нельзя удалить используемую позицию |
| order_items | quantity | CHECK > 0 | Количество положительное |
