-- ================================
-- SNSI PROJECT DATABASE SCHEMA
-- ================================

-- USERS TABLE
-- 1 User = 1 District
-- ADMIN has district_id = 'ALL'
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT CHECK(role IN ('USER', 'ADMIN')) NOT NULL,
    district_id TEXT NOT NULL
);

-- --------------------------------

-- SOIL DATA + SNSI TABLE
CREATE TABLE IF NOT EXISTS soil_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    district_id TEXT NOT NULL,
    crop TEXT NOT NULL,
    pH REAL NOT NULL,
    N REAL NOT NULL,
    P REAL NOT NULL,
    K REAL NOT NULL,
    OC REAL NOT NULL,
    snsi REAL NOT NULL,
    created_at TEXT NOT NULL
);

-- --------------------------------
-- INDEXES (Performance)
CREATE INDEX IF NOT EXISTS idx_soil_district
ON soil_data(district_id);

CREATE INDEX IF NOT EXISTS idx_soil_date
ON soil_data(created_at);

-- --------------------------------
-- DEFAULT ADMIN USER
INSERT OR IGNORE INTO users (username, password, role, district_id)
VALUES ('admin', 'admin123', 'ADMIN', 'ALL');

-- --------------------------------
-- SAMPLE DISTRICT USERS (OPTIONAL)
INSERT OR IGNORE INTO users (username, password, role, district_id) VALUES
('user_d01', 'user123', 'USER', 'D01'),
('user_d02', 'user123', 'USER', 'D02'),
('user_d03', 'user123', 'USER', 'D03'),
('user_d04', 'user123', 'USER', 'D04'),
('user_d05', 'user123', 'USER', 'D05'),
('user_d06', 'user123', 'USER', 'D06'),
('user_d07', 'user123', 'USER', 'D07'),
('user_d08', 'user123', 'USER', 'D08'),
('user_d09', 'user123', 'USER', 'D09'),
('user_d10', 'user123', 'USER', 'D10');
