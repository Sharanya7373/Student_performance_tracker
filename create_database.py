import sqlite3

# Create database and tables
conn = sqlite3.connect("students.db")
c = conn.cursor()

# Students table
c.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_number TEXT UNIQUE NOT NULL
)
''')

# Marks table
c.execute('''
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    subject TEXT,
    marks REAL,
    FOREIGN KEY (student_id) REFERENCES students (id)
)
''')

conn.commit()
conn.close()

print("Database created successfully!")
