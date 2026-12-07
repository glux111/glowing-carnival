# Сопоставление типов — работа №2

| Тип SQLite | Тип демоэкзамена | Комментарий |
|---|---|---|
| INTEGER | INTEGER | Целые идентификаторы и количества |
| TEXT | VARCHAR | Строковые значения |
| TEXT (ISO 8601) | DATE | Дата хранится в SQLite как текст ISO 8601 |
| REAL | NUMERIC | Цена и размер с дробной частью |
| NUMERIC | NUMERIC | Число с фиксированной точностью |

## 12 полей задания 1.5
| Обозначение | Поле | Назначение | SQLite | Тип демоэкзамена |
|---|---|---|---|---|
| А | user_id | Идентификатор пользователя | INTEGER | INTEGER |
| Б | last_name | Фамилия | TEXT | VARCHAR |
| В | login | Логин | TEXT | VARCHAR |
| Г | order_date | Дата заказа | TEXT (ISO 8601) | DATE |
| Д | product_name | Наименование товара | TEXT | VARCHAR |
| Е | image_path | Путь к изображению | TEXT | VARCHAR |
| Ж | size_value | Размер обуви, возможна половина | REAL | NUMERIC |
| З | quantity_available | Доступное количество | INTEGER | INTEGER |
| И | price | Цена товара | REAL | NUMERIC |
| К | quantity | Количество в заказе | INTEGER | INTEGER |
| Л | price | Цена позиции заказа | REAL | NUMERIC |
| М | order_id | Идентификатор заказа | INTEGER | INTEGER |

Ответ: А — INTEGER; Б — VARCHAR; В — VARCHAR; Г — DATE; Д — VARCHAR; Е — VARCHAR; Ж — NUMERIC; З — INTEGER; И — NUMERIC; К — INTEGER; Л — NUMERIC; М — INTEGER.
