import sqlite3

DB_PATH = "hotel.db"


def get_connection():
    """Open the database file (SQLite creates it if it doesn't exist)."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")  # make SQLite enforce REFERENCES
    return conn


def create_tables():
    """Run schema.sql to create the 3 tables."""
    conn = get_connection()
    with open("schema.sql", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.close()


def add_sample_data():
    """Insert a few rooms and guests. OR IGNORE skips rows that already exist."""
    conn = get_connection()
    conn.executemany(
        "INSERT OR IGNORE INTO rooms (room_id, room_type, price_per_night) VALUES (?, ?, ?)",
        [(101, "Single", 50), (102, "Double", 80), (201, "Suite", 150)],
    )
    conn.executemany(
        "INSERT OR IGNORE INTO guests (full_name, email, phone) VALUES (?, ?, ?)",
        [("Amr Khaled", "amr@example.com", "01000000000"),
         ("Sara Ali", "sara@example.com", None)],
    )
    conn.commit()
    conn.close()


def is_room_available(conn, room_id, check_in, check_out):
    """True if no confirmed booking of this room overlaps the requested dates."""
    count = conn.execute(
        """
        SELECT COUNT(*) FROM bookings
        WHERE room_id = ?
          AND status = 'confirmed'
          AND check_in < ?      -- existing stay starts before the new one ends
          AND check_out > ?     -- and ends after the new one starts
        """,
        (room_id, check_out, check_in),
    ).fetchone()[0]
    return count == 0


def book_room(guest_id, room_id, check_in, check_out):
    """Create a booking and return its id, or None if the room is taken."""
    conn = get_connection()
    try:
        if not is_room_available(conn, room_id, check_in, check_out):
            print(f"Room {room_id} is not available from {check_in} to {check_out}.")
            return None
        cur = conn.execute(
            "INSERT INTO bookings (guest_id, room_id, check_in, check_out) VALUES (?, ?, ?, ?)",
            (guest_id, room_id, check_in, check_out),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def cancel_booking(booking_id):
    """Mark a booking as cancelled (we keep the row for history)."""
    conn = get_connection()
    conn.execute("UPDATE bookings SET status = 'cancelled' WHERE booking_id = ?", (booking_id,))
    conn.commit()
    conn.close()


def guest_bookings(email):
    """All bookings of one guest, with the room and the total price."""
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT b.booking_id, g.full_name, r.room_id, r.room_type,
               b.check_in, b.check_out, b.status,
               (julianday(b.check_out) - julianday(b.check_in)) * r.price_per_night AS total_price
        FROM bookings b
        JOIN guests g ON b.guest_id = g.guest_id
        JOIN rooms  r ON b.room_id  = r.room_id
        WHERE g.email = ?
        ORDER BY b.check_in
        """,
        (email,),
    ).fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    create_tables()
    add_sample_data()

    first = book_room(1, 101, "2027-01-10", "2027-01-13")
    print("Booked, booking id:", first)

    # Same room, overlapping dates -> should be refused
    print("Overlap test:", book_room(2, 101, "2027-01-12", "2027-01-14"))

    second = book_room(1, 201, "2027-02-01", "2027-02-03")
    cancel_booking(second)

    print("\nAmr's bookings:")
    for row in guest_bookings("amr@example.com"):
        print(row)
