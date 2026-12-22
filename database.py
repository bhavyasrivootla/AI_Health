import sqlite3


def get_db_connection():
    conn = sqlite3.connect("database.db", timeout=30.0)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout = 30000;")
    return conn


def init_db():
    conn = get_db_connection()
    try:
        cur = conn.cursor()

        # ================= USERS =================
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','doctor','patient')),
            specialization TEXT   -- ✅ NEW COLUMN
        )
        """)

        # ================= PATIENTS =================
        cur.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT NOT NULL,
            age INTEGER,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """)

        # ================= REPORTS =================
        cur.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            category TEXT,
            disease TEXT,
            confidence REAL,
            severity TEXT,
            infection TEXT,
            risk TEXT,
            image_path TEXT,
            gradcam_path TEXT,
            segmentation_path TEXT,
            doctor_id INTEGER,          -- ✅ NEW
            status TEXT DEFAULT 'New',  -- ✅ NEW
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(patient_id) REFERENCES patients(id),
            FOREIGN KEY(doctor_id) REFERENCES users(id)
        )
        """)

        # ================= DOCTOR NOTES =================
        cur.execute("""
        CREATE TABLE IF NOT EXISTS doctor_notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id INTEGER,
            doctor_id INTEGER,
            advice TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(report_id) REFERENCES reports(id),
            FOREIGN KEY(doctor_id) REFERENCES users(id)
        )
        """)

        # ================= INDEXES =================
        cur.execute("CREATE INDEX IF NOT EXISTS idx_reports_patient ON reports(patient_id)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_reports_category ON reports(category)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_notes_report ON doctor_notes(report_id)")

        # ================= DEFAULT ADMIN =================
        cur.execute("""
        INSERT OR IGNORE INTO users (id, username, password, role, specialization)
        VALUES (1, 'admin', 'admin123', 'admin', NULL)
        """)

        conn.commit()
    finally:
        conn.close()