
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS services;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'staff'
);

CREATE TABLE services (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    duration_minutes INTEGER NOT NULL,
    price_cents INTEGER NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    service_id INTEGER NOT NULL,
    client_name TEXT NOT NULL,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Booked',
    notes TEXT DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (service_id) REFERENCES services(id)
);

INSERT INTO services
(name, duration_minutes, price_cents, active)
VALUES
('Women''s Haircut', 45, 4500, 1),
('Men''s Haircut', 30, 3000, 1),
('Hair Coloring', 90, 8500, 1),
('Highlights', 120, 12000, 1),
('Deep Conditioning', 30, 4000, 1),
('Blowout', 45, 3500, 1);

INSERT INTO appointments
(service_id, client_name, date, time, status)
VALUES
(1, 'Maria Lopez', '2026-12-08', '10:00 AM', 'Booked'),
(2, 'James Brown', '2026-12-08', '11:00 AM', 'Booked'),
(3, 'Ana Garcia', '2026-12-09', '01:00 PM', 'Booked');

