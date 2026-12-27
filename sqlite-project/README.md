# 🏨 Hotel Booking Database

A small hotel reservation system built with **SQLite** and **Python**. It creates a database from scratch, connects to it from Python, and handles real booking tasks: booking a room, blocking double bookings, cancelling, and looking up a guest's reservations with the total price.

> **Why this project?** At work I built an AI voice agent that books, looks up, and cancels hotel reservations through a hotel's booking API. This project is a simple version of the database that sits behind an API like that.

---

## ✨ What it does

| Feature | Function | Example |
|---|---|---|
| 🛏️ Book a room | `book_room()` | Amr books room 101 from Jan 10 to Jan 13 |
| 🚫 Block double bookings | `is_room_available()` | Sara can't book room 101 on Jan 12, because it's taken |
| ❌ Cancel a booking | `cancel_booking()` | The booking stays in the table, marked `cancelled` |
| 🔎 Look up a guest's bookings | `guest_bookings()` | Shows every booking for an email, with the total price |

---

## 🗂️ Database design

Three tables. A guest can have many bookings, and a room can appear in many bookings, at different dates.

```mermaid
erDiagram
    guests ||--o{ bookings : "makes"
    rooms  ||--o{ bookings : "is booked in"

    guests {
        INTEGER guest_id PK
        TEXT full_name
        TEXT email UK
        TEXT phone
    }
    rooms {
        INTEGER room_id PK
        TEXT room_type
        REAL price_per_night
    }
    bookings {
        INTEGER booking_id PK
        INTEGER guest_id FK
        INTEGER room_id FK
        TEXT check_in
        TEXT check_out
        TEXT status
    }
```

| Table | One row means | Key columns |
|---|---|---|
| `guests` | one hotel guest | `guest_id` (primary key), `email` (unique) |
| `rooms` | one room in the hotel | `room_id` (the room number), `room_type`, `price_per_night` |
| `bookings` | one guest staying in one room for some nights | `guest_id` → guests, `room_id` → rooms, `check_in`, `check_out`, `status` |

### 🛡️ Rules the database enforces

The database itself refuses bad data, so mistakes can't slip in from the code:

| Rule | How | If someone breaks it |
|---|---|---|
| Every guest has a different email | `UNIQUE` | the insert is rejected |
| Room type is Single, Double, or Suite | `CHECK` | the insert is rejected |
| Price per night is above 0 | `CHECK` | the insert is rejected |
| Check-out is after check-in | `CHECK` | `CHECK constraint failed` |
| A booking must point to a real guest and room | `FOREIGN KEY` + `PRAGMA foreign_keys = ON` | `FOREIGN KEY constraint failed` |
| No two confirmed bookings for the same room on the same dates | checked in Python by `is_room_available()` | the booking is refused with a message |

---

## ⚙️ How a booking works

```mermaid
flowchart LR
    A["book_room(guest, room, dates)"] --> B{"Is the room free<br>on those dates?"}
    B -- "Yes" --> C["INSERT the booking<br>status = confirmed"]
    C --> D["Return the booking id"]
    B -- "No" --> E["Print 'not available'<br>Return None"]
```

**Overlap check:** two stays in the same room clash when the existing one **starts before** the new one ends **and ends after** the new one starts. In SQL:

```sql
WHERE room_id = ?
  AND status = 'confirmed'
  AND check_in  < :new_check_out
  AND check_out > :new_check_in
```

**Total price:** `julianday()` turns a date into a day number, so `check_out − check_in` gives the number of nights:

```sql
(julianday(check_out) - julianday(check_in)) * price_per_night
```

---

## 📁 Project files

```
sqlite-project/
├── schema.sql     ← creates the 3 tables and their rules
├── hotel_db.py    ← connects to the database and holds all the functions
└── README.md      ← this file
```

`hotel.db` is created automatically when you run the code, so it isn't stored in the repo.

---

## ▶️ How to run

You only need Python 3. `sqlite3` is built in, so there's nothing to install.

```bash
cd sqlite-project
python hotel_db.py
```

**Output:**

```
Booked, booking id: 1
Room 101 is not available from 2027-01-12 to 2027-01-14.
Overlap test: None

Amr's bookings:
(1, 'Amr Khaled', 101, 'Single', '2027-01-10', '2027-01-13', 'confirmed', 150.0)
(2, 'Amr Khaled', 201, 'Suite', '2027-02-01', '2027-02-03', 'cancelled', 300.0)
```

What happened, line by line:
1. Amr booked **room 101** for 3 nights. It worked, and he got booking id **1**.
2. Sara tried room 101 from Jan 12 to Jan 14. That overlaps Amr's stay, so it was **refused**.
3. Amr booked **suite 201**, then cancelled it. The row is kept, marked **cancelled**.
4. Amr's bookings show both stays with the total price: 3 nights × 50 = **150** and 2 nights × 150 = **300**.

> To start fresh, delete `hotel.db` and run the script again.

---

## 🧠 What I practiced

- Creating a SQLite database and designing tables with **primary keys**, **foreign keys**, `UNIQUE`, and `CHECK` rules
- Connecting to a database from Python with `sqlite3`: `connect`, `execute`, `executemany`, `executescript`, `commit`, `close`
- Writing **parameterized queries** (`?`) to keep inputs safe from SQL injection
- Using `INSERT OR IGNORE` so the script can run many times without duplicating data
- Joining 3 tables and calculating prices from dates with `julianday()`
- Turning business rules (no double bookings) into code

## 🚀 Next steps

- `modify_booking()` to change the dates or room of an existing booking, after checking availability
- `find_free_rooms(check_in, check_out)` to list the rooms that are free on given dates
- A small FastAPI layer so an app or AI agent can call these functions over HTTP

---

**Tools:** Python · SQLite (`sqlite3`)
