-- 1. Rename password column if old schema is used
ALTER TABLE users
    RENAME COLUMN password TO password_hash;

-- 2. Add role column if missing
ALTER TABLE users
    ADD COLUMN IF NOT EXISTS role VARCHAR(20);

-- 3. Fill missing roles
UPDATE users
SET role = 'client'
WHERE role IS NULL;

-- 4. Make specific user admin
UPDATE users
SET role = 'admin'
WHERE username = 'admin';

-- 5. Replace plain password values with demo SHA-256 hash for '1234'
UPDATE users
SET password_hash = '03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4'
WHERE username IN ('admin', 'client1', 'client2');

-- 6. Make columns safer after migration
ALTER TABLE users
    ALTER COLUMN username SET NOT NULL;

ALTER TABLE users
    ALTER COLUMN password_hash SET NOT NULL;

ALTER TABLE users
    ALTER COLUMN role SET NOT NULL;