INSERT INTO users (username, password_hash, full_name, role)
VALUES
    ('admin', 'admin123_hash', 'System Administrator', 'admin'),
    ('client1', 'client123_hash', 'Ivan Petrenko', 'client'),
    ('client2', 'client123_hash', 'Olena Shevchenko', 'client');

INSERT INTO cars (brand, model, manufacture_year, plate_number, color, price_per_day, status)
VALUES
    ('Toyota', 'Corolla', 2020, 'AA1234KT', 'White', 1200.00, 'available'),
    ('Honda', 'Civic', 2021, 'BC5678HH', 'Black', 1400.00, 'available'),
    ('BMW', 'X5', 2019, 'KA9001OP', 'Gray', 2500.00, 'maintenance'),
    ('Skoda', 'Octavia', 2022, 'AE7788II', 'Blue', 1300.00, 'available'),
    ('Volkswagen', 'Passat', 2018, 'BH4455TT', 'Silver', 1500.00, 'rented');

INSERT INTO orders (user_id, car_id, passport_data, rental_start, rental_end, total_price, status, rejection_reason)
VALUES
    (2, 1, 'Паспорт: МК123456, виданий Шевченківським РВ', '2026-04-10', '2026-04-12', 2400.00, 'pending', NULL),
    (2, 2, 'Паспорт: МК123456, виданий Шевченківським РВ', '2026-04-15', '2026-04-18', 5600.00, 'approved', NULL),
    (3, 4, 'Паспорт: СН654321, виданий Личаківським РВ', '2026-04-20', '2026-04-22', 3900.00, 'rejected', 'Некоректні паспортні дані'),
    (3, 5, 'Паспорт: СН654321, виданий Личаківським РВ', '2026-04-01', '2026-04-03', 4500.00, 'paid', NULL);

INSERT INTO payments (order_id, amount, payment_method, payment_status)
VALUES
    (4, 4500.00, 'card', 'paid');

INSERT INTO returns (order_id, returned_at, fuel_level, mileage, notes)
VALUES
    (4, CURRENT_TIMESTAMP, 'full', 45200, 'Автомобіль повернено вчасно');

INSERT INTO damage_invoices (order_id, description, repair_cost, invoice_status)
VALUES
    (4, 'Подряпина на задньому бампері', 3200.00, 'unpaid');