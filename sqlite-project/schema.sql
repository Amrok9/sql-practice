CREATE TABLE IF NOT EXISTS guests (
    guest_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name  TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    phone      TEXT
);

CREATE TABLE IF NOT EXISTS rooms (
    room_id          INTEGER PRIMARY KEY,
    room_type        TEXT NOT NULL CHECK (room_type IN ('Single', 'Double', 'Suite')),
    price_per_night  REAL NOT NULL CHECK (price_per_night > 0)
);

CREATE TABLE IF NOT EXISTS bookings (
    booking_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    guest_id    INTEGER NOT NULL REFERENCES guests(guest_id),
    room_id     INTEGER NOT NULL REFERENCES rooms(room_id),
    check_in    TEXT NOT NULL,   -- 'YYYY-MM-DD'
    check_out   TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'confirmed' CHECK (status IN ('confirmed', 'cancelled')),
    CHECK (check_out > check_in)
);
