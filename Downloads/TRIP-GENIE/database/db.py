import os
import sqlite3
from flask import current_app

def get_connection():
    db_path = current_app.config["DATABASE_PATH"]
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS trips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                destination TEXT NOT NULL,
                source TEXT,
                start_date TEXT,
                end_date TEXT,
                days INTEGER NOT NULL,
                travellers INTEGER NOT NULL,
                budget REAL NOT NULL,
                currency TEXT NOT NULL,
                interests TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_trip(details):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO trips
            (destination, source, start_date, end_date, days, travellers, budget, currency, interests)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            details["destination"], details["source"], details["start_date"],
            details["end_date"], details["days"], details["travellers"],
            details["budget"], details["currency"], ", ".join(details["interests"])
        ))
        return cursor.lastrowid

def recent_trips(limit=5):
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM trips ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
