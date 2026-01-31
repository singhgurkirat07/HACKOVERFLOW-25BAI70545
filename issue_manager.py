import sqlite3
import os
from ai_priority import ai_decide_priority

# ---------- DB PATH ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")


# ---------- CREATE ISSUE ----------
def create_issue(category, description, student_uid):
    # check student exists and is a student
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT role FROM users WHERE uid = ?",
        (student_uid,)
    )

    user = cursor.fetchone()

    if not user or user[0] != "student":
        conn.close()
        return None, "Invalid UID or you are not a registered student"

    # decide priority
    priority, _, _, _ = ai_decide_priority(description)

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


# ---------- GET ALL ISSUES ----------
def get_all_issues():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, student_uid, category, description,
               priority, status, assigned_to, created_at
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


# ---------- ASSIGN ISSUE ----------
def assign_issue(issue_id, assignee):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE issues
        SET assigned_to = ?, status = 'In Progress'
        WHERE id = ?
    """, (assignee, issue_id))

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    return updated > 0


# ---------- UPDATE ISSUE STATUS ----------
def update_issue_status(issue_id, new_status):
    allowed = ["Open", "In Progress", "Resolved", "Closed"]

    if new_status not in allowed:
        return None, "Invalid status"

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE issues
        SET status = ?
        WHERE id = ?
    """, (new_status, issue_id))

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if not updated:
        return None, "Issue not found"

    return True, None
