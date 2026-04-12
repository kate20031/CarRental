DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS cars CASCADE;
DROP TABLE IF EXISTS users CASCADE;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin', 'client'))
);

CREATE TABLE cars (
    id SERIAL PRIMARY KEY,
    brand VARCHAR(100) NOT NULL,
    model VARCHAR(100) NOT NULL,
    plate_number VARCHAR(20) UNIQUE NOT NULL,
    price_per_day NUMERIC(10, 2) NOT NULL CHECK (price_per_day >= 0),
    is_available BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    car_id INTEGER NOT NULL REFERENCES cars(id) ON DELETE CASCADE,

    client_full_name VARCHAR(150) NOT NULL,
    passport_data VARCHAR(150) NOT NULL,

    rent_start DATE NOT NULL,
    rent_end DATE NOT NULL,
    total_amount NUMERIC(10, 2) NOT NULL CHECK (total_amount >= 0),

    payment_status VARCHAR(20) NOT NULL DEFAULT 'unpaid'
        CHECK (payment_status IN ('unpaid', 'paid')),

    order_status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (order_status IN ('pending', 'approved', 'rejected', 'returned')),

    rejection_reason TEXT,
    damage_info TEXT,
    repair_bill NUMERIC(10, 2) NOT NULL DEFAULT 0 CHECK (repair_bill >= 0),

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT valid_rent_period CHECK (rent_end >= rent_start)
);

CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_cars_available ON cars(is_available);
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_orders_car_id ON orders(car_id);
CREATE INDEX idx_orders_order_status ON orders(order_status);
CREATE INDEX idx_orders_payment_status ON orders(payment_status);

INSERT INTO users (username, password_hash, role)
VALUES
('admin', '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918', 'admin'),
('client', '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918', 'client');

ALTER TABLE cars ADD COLUMN year INT;
ALTER TABLE cars ADD COLUMN color VARCHAR(50);
ALTER TABLE cars ADD COLUMN status VARCHAR(20);
ALTER TABLE cars ADD COLUMN image_url TEXT;

INSERT INTO cars (brand, model, plate_number, price_per_day, is_available) VALUES
('Toyota', 'Camry', 'AA1234BB', 1200, true),
('BMW', 'X5', 'AA5678CC', 2500, true),
('Audi', 'A6', 'AA9012DD', 2200, true),
('Mercedes', 'C-Class', 'AA3456EE', 2400, true),
('Volkswagen', 'Passat', 'AA7890FF', 1500, true);

ALTER TABLE users ADD COLUMN passport_data VARCHAR(150);
ALTER TABLE users ADD COLUMN full_name VARCHAR(150);

ALTER TABLE orders DROP CONSTRAINT orders_order_status_check;
ALTER TABLE orders
ADD CONSTRAINT orders_order_status_check
CHECK (order_status IN (
    'pending',
    'approved',
    'active',
    'completed',
    'rejected'
));