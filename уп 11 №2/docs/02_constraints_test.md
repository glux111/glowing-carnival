# Результаты проверки ограничений — работа №2

Проверки выполняются скриптом `python src/db_test_constraints.py`. Он проверяет UNIQUE, NOT NULL, CHECK, FOREIGN KEY, ON DELETE RESTRICT и ON DELETE CASCADE. Каждый отрицательный тест изолирован savepoint и откатывается, поэтому исходные тестовые записи не изменяются.

| Ограничение | Ожидаемый результат |
|---|---|
| UNIQUE на login | SQLite отклоняет повторный логин |
| NOT NULL на last_name | SQLite отклоняет NULL |
| CHECK на price | SQLite отклоняет отрицательную цену |
| CHECK на quantity_available | SQLite отклоняет отрицательный остаток |
| FOREIGN KEY на role_id | SQLite отклоняет несуществующую роль |
| ON DELETE RESTRICT | SQLite запрещает удаление используемой роли/пользователя/товара |
| ON DELETE CASCADE | При удалении заказа его строки удаляются автоматически |
