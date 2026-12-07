SELECT * FROM roles;
SELECT * FROM users;
SELECT * FROM products;
SELECT * FROM sizes;
SELECT * FROM stock_items;
SELECT * FROM orders;
SELECT * FROM order_items;

SELECT p.product_name, s.size_value, si.quantity_available
FROM stock_items si
JOIN products p ON p.product_id = si.product_id
JOIN sizes s ON s.size_id = si.size_id
ORDER BY p.product_name, s.size_value;

SELECT o.order_id, o.order_date, u.last_name, u.first_name,
       SUM(oi.quantity * oi.price) AS order_total
FROM orders o
JOIN users u ON u.user_id = o.user_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY o.order_id;
