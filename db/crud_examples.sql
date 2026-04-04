-- =========================================
-- USERS CRUD
-- =========================================

-- CREATE
INSERT INTO users (username, password_hash, full_name, role)
VALUES ('new_client', 'some_hash', 'Test Client', 'client');

-- READ
SELECT id, username, full_name, role, created_at
FROM users
ORDER BY id;

SELECT id, username, full_name, role
FROM users
WHERE username = 'admin';

-- UPDATE
UPDATE users
SET full_name = 'Updated Client Name'
WHERE username = 'new_client';

-- DELETE
DELETE FROM users
WHERE username = 'new_client';


-- =========================================
-- CARS CRUD
-- =========================================

-- CREATE
INSERT INTO cars (brand, model, manufacture_year, plate_number, color, price_per_day, status)
VALUES ('Ford', 'Focus', 2020, 'AX1111KK', 'Red', 1100.00, 'available');

-- READ
SELECT id, brand, model, manufacture_year, plate_number, color, price_per_day, status
FROM cars
ORDER BY id;

SELECT *
FROM cars
WHERE status = 'available';

SELECT *
FROM cars
WHERE id = 1;

-- UPDATE
UPDATE cars
SET status = 'reserved'
WHERE id = 1;

UPDATE cars
SET price_per_day = 1350.00
WHERE plate_number = 'AX1111KK';

-- DELETE
DELETE FROM cars
WHERE plate_number = 'AX1111KK';


-- =========================================
-- ORDERS CRUD
-- =========================================

-- CREATE
INSERT INTO orders (
    user_id,
    car_id,
    passport_data,
    rental_start,
    rental_end,
    total_price,
    status
)
VALUES (
    2,
    1,
    'Паспорт: ТТ112233, виданий Голосіївським РВ',
    '2026-04-25',
    '2026-04-28',
    3600.00,
    'pending'
);

-- READ
SELECT *
FROM orders
ORDER BY id;

SELECT *
FROM orders
WHERE user_id = 2
ORDER BY created_at DESC;

SELECT *
FROM orders
WHERE status = 'pending';

-- UPDATE: approve order
UPDATE orders
SET status = 'approved',
    rejection_reason = NULL
WHERE id = 1;

-- UPDATE: reject order
UPDATE orders
SET status = 'rejected',
    rejection_reason = 'Недостатньо документів'
WHERE id = 1;

-- UPDATE: after payment
UPDATE orders
SET status = 'paid'
WHERE id = 1;

-- UPDATE: after car issued to client
UPDATE orders
SET status = 'active'
WHERE id = 1;

-- UPDATE: after return
UPDATE orders
SET status = 'returned'
WHERE id = 1;

-- DELETE
DELETE FROM orders
WHERE id = 9999;


-- =========================================
-- PAYMENTS CRUD
-- =========================================

-- CREATE
INSERT INTO payments (order_id, amount, payment_method, payment_status)
VALUES (1, 2400.00, 'card', 'paid');

-- READ
SELECT *
FROM payments
ORDER BY id;

SELECT *
FROM payments
WHERE order_id = 1;

-- UPDATE
UPDATE payments
SET payment_status = 'refunded'
WHERE id = 1;

-- DELETE
DELETE FROM payments
WHERE id = 9999;


-- =========================================
-- RETURNS CRUD
-- =========================================

-- CREATE
INSERT INTO returns (order_id, fuel_level, mileage, notes)
VALUES (1, 'half', 60500, 'Повернення без зауважень');

-- READ
SELECT *
FROM returns
ORDER BY id;

SELECT *
FROM returns
WHERE order_id = 1;

-- UPDATE
UPDATE returns
SET notes = 'Повернення із незначним забрудненням салону'
WHERE order_id = 1;

-- DELETE
DELETE FROM returns
WHERE id = 9999;


-- =========================================
-- DAMAGE INVOICES CRUD
-- =========================================

-- CREATE
INSERT INTO damage_invoices (order_id, description, repair_cost, invoice_status)
VALUES (1, 'Тріщина на лобовому склі', 7500.00, 'unpaid');

-- READ
SELECT *
FROM damage_invoices
ORDER BY id;

SELECT *
FROM damage_invoices
WHERE order_id = 1;

-- UPDATE
UPDATE damage_invoices
SET invoice_status = 'paid'
WHERE id = 1;

UPDATE damage_invoices
SET repair_cost = 8000.00
WHERE id = 1;

-- DELETE
DELETE FROM damage_invoices
WHERE id = 9999;


-- =========================================
-- USEFUL BUSINESS QUERIES
-- =========================================

-- Список доступних автомобілів
SELECT id, brand, model, manufacture_year, plate_number, color, price_per_day
FROM cars
WHERE status = 'available'
ORDER BY brand, model;

-- Усі замовлення з іменами клієнтів і автомобілями
SELECT
    o.id AS order_id,
    u.full_name AS client_name,
    u.username,
    c.brand,
    c.model,
    c.plate_number,
    o.rental_start,
    o.rental_end,
    o.total_price,
    o.status,
    o.rejection_reason,
    o.created_at
FROM orders o
JOIN users u ON o.user_id = u.id
JOIN cars c ON o.car_id = c.id
ORDER BY o.created_at DESC;

-- Усі неоплачені рахунки за пошкодження
SELECT
    di.id,
    di.order_id,
    di.description,
    di.repair_cost,
    di.invoice_status,
    di.issued_at
FROM damage_invoices di
WHERE di.invoice_status = 'unpaid'
ORDER BY di.issued_at DESC;