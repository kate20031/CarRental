-- =========================
-- CREATE
-- =========================

INSERT INTO users (username, password_hash, role)
VALUES (
    'client3',
    '03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4',
    'client'
);

INSERT INTO cars (brand, model, plate_number, price_per_day, is_available)
VALUES ('Audi', 'A6', 'AX2020PP', 1800.00, TRUE);

INSERT INTO orders (
    user_id,
    car_id,
    client_full_name,
    passport_data,
    rent_start,
    rent_end,
    total_amount,
    payment_status,
    order_status
)
VALUES (
    2,
    5,
    'Ivan Petrenko',
    'AA444444',
    '2026-05-01',
    '2026-05-03',
    7500.00,
    'unpaid',
    'pending'
);

-- =========================
-- READ
-- =========================

SELECT * FROM users ORDER BY id;

SELECT * FROM cars ORDER BY id;

SELECT * FROM cars WHERE is_available = TRUE ORDER BY id;

SELECT
    o.id,
    u.username,
    o.client_full_name,
    c.brand,
    c.model,
    c.plate_number,
    o.passport_data,
    o.rent_start,
    o.rent_end,
    o.total_amount,
    o.payment_status,
    o.order_status,
    COALESCE(o.rejection_reason, '-') AS rejection_reason,
    COALESCE(o.damage_info, '-') AS damage_info,
    o.repair_bill
FROM orders o
JOIN users u ON o.user_id = u.id
JOIN cars c ON o.car_id = c.id
ORDER BY o.id;

-- =========================
-- UPDATE
-- =========================

-- approve and mark as paid
UPDATE orders
SET order_status = 'approved',
    payment_status = 'paid'
WHERE id = 1;

-- reject with reason
UPDATE orders
SET order_status = 'rejected',
    rejection_reason = 'Документи не пройшли перевірку'
WHERE id = 3;

-- return car with damage and repair bill
UPDATE orders
SET order_status = 'returned',
    damage_info = 'Тріщина на фарі',
    repair_bill = 2500.00
WHERE id = 2;

-- mark car unavailable
UPDATE cars
SET is_available = FALSE
WHERE id = 5;

-- mark car available
UPDATE cars
SET is_available = TRUE
WHERE id = 4;

-- change user role
UPDATE users
SET role = 'admin'
WHERE username = 'client3';

-- =========================
-- DELETE
-- =========================

DELETE FROM orders WHERE id = 999;
DELETE FROM cars WHERE id = 999;
DELETE FROM users WHERE id = 999;