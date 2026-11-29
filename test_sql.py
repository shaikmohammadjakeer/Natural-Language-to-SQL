
import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

department = input("Enter department: ").strip().upper()

cursor.execute(
    "SELECT * FROM students WHERE department = ?",
    (department,)
)

records = cursor.fetchall()

if records:
    print("\nStudents found:")
    for row in records:
        print(row)
else:
    print("No students found.")

connection.close()
