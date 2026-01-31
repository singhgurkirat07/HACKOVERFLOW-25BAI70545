# HACKOVERFLOW-25BAI70545
# 🏨 Hostel Issue Tracking System

A full-stack web application that streamlines how hostel complaints are reported, tracked, and resolved.  
Students can raise issues easily, while staff can manage, monitor, and resolve them efficiently through a clean dashboard.

This project is built to simulate a **real-world hostel management workflow** with proper role separation, live status updates, and a structured backend.

---

## ✨ Why This Project?

In many hostels, complaints are handled informally, leading to delays and lack of transparency.  
This system solves that by:

- Giving students a clear way to report problems
- Allowing staff to track and resolve issues centrally
- Providing visibility into complaint status
- Maintaining a structured record of users and issues

---

## 🚀 Key Features

### 👩‍🎓 Student Portal
- Secure student login
- Report hostel issues with category and description
- Automatic priority assignment
- View all previously reported complaints
- Track complaint status (`Open` / `Resolved`)
- Clean, split-screen UI for reporting and history

### 🧑‍💼 Staff Dashboard
- Secure staff login
- View all complaints raised by students
- Resolve issues with a single click
- Status button changes color and text after resolving
- Add new users (students or staff)
- View all users in the system
- Filter users by role and hostel
- Toggle live user status:
  - Students: `IN / OUT`
  - Staff: `WORKING / OUT`

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript (no frameworks)

### Backend
- Python (Flask)
- SQLite database
- Flask-CORS for API access

----------------------------------

hackoverflow/
│
├── app.py # Flask backend
├── database.db # SQLite database
│
├── login.html # Login page
├── student.html # Student portal
├── staff.html # Staff dashboard
├── add_user.html # Add new users
├── users.html # User management page
│
├── styles.css # Shared styles
└── README.md


----------------------------------

---

## 🗄️ Database Design

### `users` Table
| Field | Description |
|-----|-------------|
| uid | Unique user ID (Primary Key) |
| name | Full name |
| dob | Date of birth |
| role | `student` or `staff` |
| hostel | Hostel assigned |
| password | Login password |
| status | `IN`, `OUT`, or `WORKING` |

### `issues` Table
| Field | Description |
|-----|-------------|
| id | Auto-increment issue ID |
| student_uid | Student who raised the issue |
| category | Issue category |
| description | Issue details |
| priority | High / Medium / Low |
| status | Open / Resolved |

---

## ⚙️ How to Run the Project

### 1️⃣ Prerequisites
- Python 3.10+
- Any modern web browser

### 2️⃣ Install Dependencies
```bash
pip install flask flask-cors

```
To start the backend 
->python app.py

 You must see
 ->DATABASE INITIALIZED
Running on http://127.0.0.1:5000
 AND THEN JUST OPEN THE login.html from the folder

🔐 Login Credentials Format
Staff Accounts

Staff accounts are created using Add User from the staff dashboard.

User ID format

STA-<first5letters><birthyear>


Password format

<first5letters><birthyear>


Example

UID: STA-admin2000
Password: admin2000

Student Accounts
User ID format

STU-<first5letters><birthyear>


Example

UID: STU-john2002
Password: john2002

🧭 How to Use the System
Student Workflow

Login as a student

Report a hostel issue

View the complaint under “My Reported Issues”

Track its status until resolved by staff

Staff Workflow

Login as staff

View all reported issues

Click Unresolved to mark an issue as Resolved

Add new users (students or staff)

View and manage all users

Filter users by role and hostel

Toggle live user status

🎨 UI & UX Highlights

Color-coded status buttons for clarity

Instant visual feedback on resolving issues

Role-based access control

Simple and intuitive layout

No unnecessary clutter

🧠 Design Choices

SQLite for simplicity and portability

Flask for lightweight backend handling

Backend as the single source of truth

Minimal JavaScript for clarity and control

🧪 Debugging & Testing

To inspect the database manually using Python:

import sqlite3
conn = sqlite3.connect("database.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM issues")
print(cursor.fetchall())


Restart the Flask server after backend changes.

🔮 Possible Future Improvements

Authentication tokens

Issue timestamps

Staff assignment to issues

Notifications

Pagination for large datasets


## 📁 Project Structure

