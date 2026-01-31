import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
    UPDATE users
    SET role = 'staff'
    WHERE uid = 'name'
""")

conn.commit()
conn.close()

print("Staff role fixed")
