
from database import get_connection


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade/Class: ")
    address = input("Enter Address: ")

    try:
        age = int(age)

        if age <= 0:
            print("Age must be positive.")
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students (id, name, age, grade, address)
            VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, age, grade, address))

        conn.commit()
        print("Student added successfully!")

    except ValueError:
        print("Please enter a valid age.")

    except Exception as e:
        print("Error:", e)

    finally:
        if 'conn' in locals():
            conn.close()


def view_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No students found.")
    else:
        print("\n========== STUDENT LIST ==========")

        for student in students:
            print(f"""
ID      : {student[0]}
Name    : {student[1]}
Age     : {student[2]}
Grade   : {student[3]}
Address : {student[4]}
-----------------------------------
""")

    conn.close()


def search_student():
    student_id = input("Enter Student ID: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    conn.close()

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Grade:", student[3])
        print("Address:", student[4])
    else:
        print("Student not found!")


def update_student():
    student_id = input("Enter Student ID to update: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student not found!")
        conn.close()
        return

    name = input("Enter new name: ")
    age = input("Enter new age: ")
    grade = input("Enter new grade: ")
    address = input("Enter new address: ")

    try:
        age = int(age)

        if age <= 0:
            print("Age must be positive.")
            return

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, grade = ?, address = ?
            WHERE id = ?
        """, (name, age, grade, address, student_id))

        conn.commit()
        print("Student updated successfully!")

    except ValueError:
        print("Invalid age.")

    finally:
        conn.close()


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    if not cursor.fetchone():
        print("Student not found!")
        conn.close()
        return

    cursor.execute(
        "DELETE FROM marks WHERE student_id = ?",
        (student_id,)
    )

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    print("Student deleted successfully!")


def add_marks():
    student_id = input("Enter Student ID: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    if not cursor.fetchone():
        print("Student not found!")
        conn.close()
        return

    subject = input("Enter Subject Name: ")

    try:
        marks = float(input("Enter Marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        cursor.execute("""
            INSERT INTO marks (student_id, subject, marks)
            VALUES (?, ?, ?)
            ON CONFLICT(student_id, subject)
            DO UPDATE SET marks = excluded.marks
        """, (student_id, subject, marks))

        conn.commit()
        print("Marks added successfully!")

    except ValueError:
        print("Please enter valid marks.")

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


def calculate_result():
    student_id = input("Enter Student ID: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student not found!")
        conn.close()
        return

    cursor.execute("""
        SELECT subject, marks
        FROM marks
        WHERE student_id = ?
    """, (student_id,))

    marks = cursor.fetchall()
    conn.close()

    if not marks:
        print("No marks available.")
        return

    total = sum(mark[1] for mark in marks)
    percentage = total / len(marks)

    print("\n========== STUDENT RESULT ==========")
    print("Student Name:", student[0])

    for subject, score in marks:
        print(f"{subject}: {score}")

    print("------------------------------------")
    print("Total Marks:", total)
    print("Percentage:", round(percentage, 2), "%")
    print("====================================")
