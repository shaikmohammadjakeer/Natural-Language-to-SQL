
import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")

# Create cursor
cursor = connection.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    marks INTEGER
)
""")

# Insert sample records
students = [
    (1, "Rahul", "CSE", 85),
    (2, "Priya", "ECE", 92),
    (3, "Arjun", "CSE", 75),
    (4, "Sana", "AI", 95),
    (5, "Kiran", "ECE", 68)
]

cursor.executemany("""
INSERT OR IGNORE INTO students
(id, name, department, marks)
VALUES (?, ?, ?, ?)
""", students)

# Save changes
connection.commit()

print("Database created successfully!")

# Close connection
connection.close()
