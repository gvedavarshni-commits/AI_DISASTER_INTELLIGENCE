import sqlite3
import os


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_NAME = os.path.join(BASE_DIR, "incidents.db")


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    conn = sqlite3.connect(DB_NAME)

    return conn


# ==========================================
# CREATE DATABASE AND TABLE
# ==========================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            report TEXT NOT NULL,

            incident_type TEXT,

            urgency TEXT,

            location TEXT,

            priority_score REAL,

            priority_level TEXT,

            status TEXT DEFAULT 'UNVERIFIED',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()
    conn.close()

    migrate_database()


# ==========================================
# DATABASE MIGRATION
# ==========================================

def migrate_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(incidents)")

    columns = [
        column[1]
        for column in cursor.fetchall()
    ]

    required_columns = {

        "report": "TEXT",

        "incident_type": "TEXT",

        "urgency": "TEXT",

        "location": "TEXT",

        "priority_score": "REAL",

        "priority_level": "TEXT",

        "status": "TEXT DEFAULT 'UNVERIFIED'",

        "created_at": "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"

    }

    for column_name, column_type in required_columns.items():

        if column_name not in columns:

            cursor.execute(
                f"""
                ALTER TABLE incidents
                ADD COLUMN {column_name} {column_type}
                """
            )

    cursor.execute("""
        UPDATE incidents
        SET status = 'UNVERIFIED'
        WHERE status IS NULL OR status = ''
    """)

    conn.commit()
    conn.close()


# ==========================================
# ADD INCIDENT
# ==========================================

def add_incident(
    report,
    incident_type,
    urgency,
    location,
    priority_score,
    priority_level
):

    conn = get_connection()
    cursor = conn.cursor()

    status = "UNVERIFIED"

    cursor.execute("""
        INSERT INTO incidents (

            report,
            incident_type,
            urgency,
            location,
            priority_score,
            priority_level,
            status

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)

    """, (

        report,
        incident_type,
        urgency,
        location,
        priority_score,
        priority_level,
        status

    ))

    conn.commit()

    incident_id = cursor.lastrowid

    conn.close()

    return incident_id


# ==========================================
# GET ALL INCIDENTS
# ==========================================

def get_incidents():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            report,
            incident_type,
            urgency,
            location,
            priority_score,
            priority_level,
            status,
            created_at

        FROM incidents

        ORDER BY id DESC
    """)

    incidents = cursor.fetchall()

    conn.close()

    return incidents


# ==========================================
# UPDATE INCIDENT STATUS
# ==========================================

def update_status(incident_id, new_status):

    allowed_statuses = [
        "VERIFIED",
        "REJECTED",
        "UNVERIFIED"
    ]

    if new_status not in allowed_statuses:

        raise ValueError("Invalid incident status")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE incidents

        SET status = ?

        WHERE id = ?

    """, (new_status, incident_id))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    return updated > 0


# ==========================================
# GET INCIDENT BY ID
# ==========================================

def get_incident_by_id(incident_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM incidents
        WHERE id = ?
    """, (incident_id,))

    incident = cursor.fetchone()

    conn.close()

    return incident


# ==========================================
# DELETE INCIDENT
# ==========================================

def delete_incident(incident_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM incidents
        WHERE id = ?
    """, (incident_id,))

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted > 0


# ==========================================
# DATABASE STATISTICS
# ==========================================

def get_database_metrics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM incidents
    """)

    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM incidents
        WHERE status = 'VERIFIED'
    """)

    verified = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM incidents
        WHERE status = 'REJECTED'
    """)

    rejected = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM incidents
        WHERE status = 'UNVERIFIED'
    """)

    unverified = cursor.fetchone()[0]

    conn.close()

    return {
        "total": total,
        "verified": verified,
        "rejected": rejected,
        "unverified": unverified
    }


# ==========================================
# TEST DATABASE
# ==========================================

if __name__ == "__main__":

    create_database()

    print("Database created successfully!")

    print("\nDatabase Metrics:")

    print(get_database_metrics())

    print("\nAll Incidents:")

    for incident in get_incidents():

        print(incident)