import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT NOT NULL,
        age INTEGER NOT NULL
    )
""")

# function to add students
def add_student(name, address, age):
    cursor.execute("""
        INSERT INTO students (name, address, age)
        VALUES(?,?,?)

    """, (name, address, age))

    # save the changes
    conn.commit()

    print("\nStudent added successfully\n")

# function to update records
def update_student(student_id, name, address, age):
    cursor.execute("""
        UPDATE students SET name = ?, address = ?, age = ? where id = ?
    """,(name, address, age, student_id))

    conn.commit()

    if cursor.rowcount == 0:
        print("Student not found")

    else:
        print("Student record updated successfully")


# function to search records
def search_student(name):
    cursor.execute("""
        SELECT id, name, address, age
        FROM students
        WHERE name LIKE ?
    """, (f"%{name.strip()}%",))

    students = cursor.fetchall()

    if not students:
        print("Student not found.")

    for student_id, student_name, address, age in students:
        print(f"ID: {student_id}")
        print(f"Name: {student_name}")
        print(f"Address: {address}")
        print(f"Age: {age}")

# function to delete student records
def delete_student(student_id):
    cursor.execute("""
        DELETE FROM students where id = ?
    """, (student_id,))

    conn.commit()

    if cursor.rowcount == 0:
        print("Student record not found")

    else:
        print("Student record deleted successfully")
