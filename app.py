from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

# ---------- PATH ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")
print("USING DATABASE:", DB_PATH)

# ---------- APP ----------
app = Flask(__name__)
CORS(app)

# ---------- DB HELPERS ----------
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # USERS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        uid TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        dob TEXT,
        role TEXT NOT NULL,
        hostel TEXT NOT NULL,
        password TEXT NOT NULL,
        status TEXT DEFAULT 'IN'
    )
    """)

    # ISSUES TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS issues (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_uid TEXT,
        category TEXT,
        description TEXT,
        priority TEXT,
        status TEXT DEFAULT 'Open'
    )
    """)

    conn.commit()
    conn.close()
    print("DATABASE INITIALIZED")

# ---------- HOME ----------
@app.route("/")
def home():
    return jsonify({"message": "Backend running"})

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    uid = data.get("uid")
    password = data.get("password")

    if not uid or not password:
        return jsonify({"error": "Missing credentials"}), 400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT uid, role, hostel FROM users WHERE uid = ? AND password = ?",
        (uid, password)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        return jsonify({"error": "Invalid username or password"}), 401

    return jsonify({
        "uid": user["uid"],
        "role": user["role"],
        "hostel": user["hostel"]
    })

# ---------- ADD USER ----------
@app.route("/add_user", methods=["POST"])
def add_user():
    data = request.json

    name = data.get("name")
    dob = data.get("dob")
    role = data.get("role")
    hostel = data.get("hostel")
    user_id = data.get("user_id")
    password = data.get("password")

    if not all([name, role, hostel, user_id, password]):
        return jsonify({"error": "Missing fields"}), 400

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT uid FROM users WHERE uid = ?", (user_id,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "User already exists"}), 400

    status = "WORKING" if role == "staff" else "IN"

    cursor.execute("""
        INSERT INTO users (uid, name, dob, role, hostel, password, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, name, dob, role, hostel, password, status))

    conn.commit()
    conn.close()

    return jsonify({"success": True}), 201

# ---------- USERS LIST + SEARCH ----------
@app.route("/users", methods=["GET"])
def get_users():
    role = request.args.get("role")
    hostel = request.args.get("hostel")
    name = request.args.get("name")  # 🔍 search by name

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT uid, name, role, hostel, status FROM users WHERE 1=1"
    params = []

    if role:
        query += " AND role = ?"
        params.append(role)

    if hostel:
        query += " AND hostel = ?"
        params.append(hostel)

    if name:
        query += " AND name LIKE ?"
        params.append(f"%{name}%")

    cursor.execute(query, params)
    users = cursor.fetchall()
    conn.close()

    return jsonify([dict(u) for u in users]), 200

# ---------- TOGGLE STATUS ----------
@app.route("/toggle_status/<uid>", methods=["PUT"])
def toggle_status(uid):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT role, status FROM users WHERE uid = ?", (uid,))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return jsonify({"error": "User not found"}), 404

    if user["role"] == "staff":
        new_status = "OUT" if user["status"] == "WORKING" else "WORKING"
    else:
        new_status = "OUT" if user["status"] == "IN" else "IN"

    cursor.execute(
        "UPDATE users SET status = ? WHERE uid = ?",
        (new_status, uid)
    )

    conn.commit()
    conn.close()

    return jsonify({"uid": uid, "status": new_status}), 200

# ---------- CREATE ISSUE (STUDENT) ----------
@app.route("/create_issue", methods=["POST"])
def create_issue():
    data = request.json
    print("CREATE ISSUE HIT:", data)  # 🔴 ADD THIS

    student_uid = data.get("student_uid")
    category = data.get("category")
    description = data.get("description")

    if not all([student_uid, category, description]):
        return jsonify({"error": "Missing fields"}), 400

    priority = "Medium"

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO issues (student_uid, category, description, priority, status)
        VALUES (?, ?, ?, ?, 'Open')
    """, (student_uid, category, description, priority))

    conn.commit()
    conn.close()

    print("ISSUE INSERTED")  # 🔴 ADD THIS

    return jsonify({"success": True}), 201


# ---------- STUDENT ISSUES ----------
@app.route("/student_issues/<uid>", methods=["GET"])
def student_issues(uid):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, category, description, priority, status
        FROM issues
        WHERE student_uid = ?
        ORDER BY id DESC
    """, (uid,))

    issues = cursor.fetchall()
    conn.close()

    return jsonify([dict(i) for i in issues]), 200

# ---------- STAFF ISSUES ----------
@app.route("/issues", methods=["GET"])
def get_all_issues():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, student_uid, category, description, priority, status
        FROM issues
        ORDER BY id DESC
    """)

    issues = cursor.fetchall()
    conn.close()

    return jsonify([dict(i) for i in issues]), 200

@app.route("/resolve_issue/<int:issue_id>", methods=["PUT"])
def resolve_issue(issue_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE issues SET status = 'Resolved' WHERE id = ?",
        (issue_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"success": True}), 200

# ---------- RUN ----------
if __name__ == "__main__":
    init_db()
    app.run(debug=False)
