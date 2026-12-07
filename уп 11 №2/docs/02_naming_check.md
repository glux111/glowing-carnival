# Проверка именования — работа №2

Все имена объектов БД используют латиницу в нижнем регистре, начинаются с буквы и содержат только латинские буквы, цифры и `_`. Имена таблиц — во множественном числе, идентификаторы имеют суффикс `_id`.

| Имя | Соответствует | Замечания |
|---|---|---|
| roles | да | множественное число |
| users | да | множественное число |
| products | да | множественное число |
| sizes | да | множественное число |
| stock_items | да | snake_case |
| orders | да | не зарезервированное слово |
| order_items | да | snake_case |
| role_id, user_id, product_id, size_id, stock_item_id, order_id, order_item_id | да | суффикс `_id` |
| login, last_name, first_name, middle_name, product_name, image_path, price, quantity, order_date | да | нижний регистр, snake_case |
