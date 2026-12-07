# Типы данных — работа №2

## Таблица roles
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| role_id | INTEGER | Идентификатор роли | да | — | PRIMARY KEY |
| role_name | TEXT | Название роли | да | — | UNIQUE |

## Таблица users
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| user_id | INTEGER | Идентификатор пользователя | да | — | PRIMARY KEY |
| last_name | TEXT | Фамилия | да | — | — |
| first_name | TEXT | Имя | да | — | — |
| middle_name | TEXT | Отчество | нет | NULL | — |
| login | TEXT | Логин | да | — | UNIQUE |
| role_id | INTEGER | Роль пользователя | да | — | FOREIGN KEY |

## Таблица products
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| product_id | INTEGER | Идентификатор товара | да | — | PRIMARY KEY |
| product_name | TEXT | Модель обуви | да | — | CHECK длины > 0 |
| category | TEXT | Категория | да | — | — |
| brand | TEXT | Производитель | да | — | — |
| description | TEXT | Описание | нет | NULL | — |
| image_path | TEXT | Путь к изображению | да | — | — |
| price | REAL | Цена | да | — | CHECK > 0 |

## Таблица sizes
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| size_id | INTEGER | Идентификатор размера | да | — | PRIMARY KEY |
| size_value | REAL | Размер обуви, включая половинные | да | — | UNIQUE |

## Таблица stock_items
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| stock_item_id | INTEGER | Идентификатор позиции каталога | да | — | PRIMARY KEY |
| product_id | INTEGER | Товар | да | — | FOREIGN KEY |
| size_id | INTEGER | Размер | да | — | FOREIGN KEY |
| quantity_available | INTEGER | Доступное количество | да | 0 | CHECK >= 0 |

## Таблица orders
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| order_id | INTEGER | Идентификатор заказа | да | — | PRIMARY KEY |
| user_id | INTEGER | Клиент | да | — | FOREIGN KEY |
| order_date | TEXT | Дата заказа ISO 8601 | да | CURRENT_DATE | — |
| status | TEXT | Статус заказа | да | 'new' | — |

## Таблица order_items
| Поле | Тип SQLite | Назначение | NOT NULL | DEFAULT | Ограничения |
|---|---|---|---|---|---|
| order_item_id | INTEGER | Идентификатор строки заказа | да | — | PRIMARY KEY |
| order_id | INTEGER | Заказ | да | — | FOREIGN KEY |
| stock_item_id | INTEGER | Товарная позиция | да | — | FOREIGN KEY |
| quantity | INTEGER | Количество пар | да | 1 | CHECK > 0 |
| price | REAL | Цена на момент заказа | да | — | CHECK > 0 |
