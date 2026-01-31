import sqlite3

def get_connection():
    return sqlite3.connect("database.db")


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            uid TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            hostel TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_uid TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT,
            status TEXT DEFAULT 'Open',
            assigned_to TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# 👉 PASTE YOUR FUNCTION HERE
def seed_users():
    conn = get_connection()
    cursor = conn.cursor()

    users = [
        ("25BAI70545", "student123", "student", "Aryabhatta Hostel"),
        ("stu101", "student123", "student", "Aryabhatta Hostel"),
        ("guri","123","staff",None)
    ]

    for u in users:
        try:
            cursor.execute(
                "INSERT INTO users (uid, password, role, hostel) VALUES (?, ?, ?, ?)",
                u
            )
        except:
            pass  # user already exists

    conn.commit()
    conn.close()


# 👉 RUN ONCE
if __name__ == "__main__":
    create_tables()
    seed_users()
    print("Database initialized and users seeded")

import sqlite3
from ai_priority import ai_decide_priority

def create_issue(category, description, student_uid):
    priority, _, _, _ = ai_decide_priority(description)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO issues (student_uid, category, description, priority)
        VALUES (?, ?, ?, ?)
    """, (student_uid, category, description, priority))

    conn.commit()
    issue_id = cursor.lastrowid
    conn.close()

    return {
        "id": issue_id,
        "student_uid": student_uid,
        "category": category,
        "description": description,
        "priority": priority,
        "status": "Open"
    }, None

def get_all_issues():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, student_uid, category, description, priority,
               status, assigned_to, created_at
        FROM issues
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    issues = []
    for r in rows:
        issues.append({
            "id": r[0],
            "student_uid": r[1],
            "category": r[2],
            "description": r[3],
            "priority": r[4],
            "status": r[5],
            "assigned_to": r[6],
            "created_at": r[7]
        })

    return issues

def assign_issue(issue_id, assignee):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE issues SET assigned_to = ?, status = 'In Progress'
        WHERE id = ?
    """, (assignee, issue_id))

    conn.commit()
    conn.close()
