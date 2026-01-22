"""
database.py
Handles database connection and operations
(SQLite based for simplicity)
"""

import sqlite3
from datetime import datetime

DB_PATH = "../database/snsi.db"


# -------------------------------
# DB CONNECTION
# -------------------------------
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------------
# INITIALIZE DATABASE
# -------------------------------
def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # USERS TABLE
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT,
        district_id TEXT
    )
    """)

    # SOIL DATA + SNSI TABLE
    cur.execute("""
    CREATE TABLE IF NOT EXISTS soil_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        district_id TEXT,
        crop TEXT,
        pH REAL,
        N REAL,
        P REAL,
        K REAL,
        OC REAL,
        snsi REAL,
        created_at TEXT
    )
    """)

    conn.commit()

    # Insert default admin (if not exists)
    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("""
        INSERT INTO users (username, password, role, district_id)
        VALUES (?, ?, ?, ?)
        """, ("admin", "admin123", "ADMIN", "ALL"))
        conn.commit()

    conn.close()


# -------------------------------
# USER OPERATIONS
# -------------------------------
def get_user_by_username(username):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )
    user = cur.fetchone()
    conn.close()

    return dict(user) if user else None


# -------------------------------
# SOIL DATA OPERATIONS
# -------------------------------
def save_soil_data(data, snsi_value):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO soil_data (
        district_id, crop, pH, N, P, K, OC, snsi, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["district_id"],
        data["crop"],
        data["pH"],
        data["N"],
        data["P"],
        data["K"],
        data["OC"],
        snsi_value,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


# -------------------------------
# SNSI FETCH (GIS + GRAPHS)
# -------------------------------
def get_latest_snsi_for_district(district_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT snsi FROM soil_data
    WHERE district_id=?
    ORDER BY created_at DESC
    LIMIT 1
    """, (district_id,))

    row = cur.fetchone()
    conn.close()

    return row["snsi"] if row else 0


def get_all_latest_snsi(district_id=None):
    conn = get_connection()
    cur = conn.cursor()

    if district_id:
        cur.execute("""
        SELECT district_id, snsi, crop, created_at
        FROM soil_data
        WHERE district_id=?
        ORDER BY created_at DESC
        LIMIT 1
        """, (district_id,))
        rows = cur.fetchall()
    else:
        cur.execute("""
        SELECT district_id, MAX(created_at) AS latest_time
        FROM soil_data
        GROUP BY district_id
        """)
        latest = cur.fetchall()

        rows = []
        for row in latest:
            cur.execute("""
            SELECT district_id, snsi, crop, created_at
            FROM soil_data
            WHERE district_id=? AND created_at=?
            """, (row["district_id"], row["latest_time"]))
            rows.extend(cur.fetchall())

    conn.close()
    return [dict(r) for r in rows]
