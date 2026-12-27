
import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


def add_student():
    student_id = input("Enter Student ID: ")

    if any(s["id"] == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade/Class: ")
    address = input("Enter Address: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade,
        "address": address,
        "marks": {}
    }

    students.append(student)
    save_students()
    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found.")
        return

    print("\n========== STUDENT LIST ==========")

    for student in students:
        print(f"""
        ID      : {student['id']}
        Name    : {student['name']}
        Age     : {student['age']}
        Grade   : {student['grade']}
        Address : {student['address']}
        --------------------------------
        """)


def search_student():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(student)
            return

    print("Student not found!")


def update_student():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter new name: ")
            student["age"] = input("Enter new age: ")
            student["grade"] = input("Enter new grade: ")
            student["address"] = input("Enter new address: ")

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found!")


def add_marks():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            subject = input("Enter Subject Name: ")

            try:
                marks = float(input("Enter Marks (0-100): "))
                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return
            except ValueError:
                print("Please enter valid marks.")
                return

            student["marks"][subject] = marks
            save_students()
            print("Marks added successfully!")
            return

    print("Student not found!")


def calculate_result():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            marks = student["marks"]

            if not marks:
                print("No marks available.")
                return

            total = sum(marks.values())
            percentage = total / len(marks)

            print("\n========== RESULT ==========")
            print("Student:", student["name"])

            for subject, score in marks.items():
                print(f"{subject}: {score}")

            print("Total Marks:", total)
            print("Percentage:", round(percentage, 2), "%")
            return

    print("Student not found!")


def main():
    while True:
        print("""
=====================================
       SCHOOL MANAGEMENT SYSTEM
=====================================
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Add Student Marks
7. Calculate Result
8. Exit
=====================================
""")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            add_marks()
        elif choice == "7":
            calculate_result()
        elif choice == "8":
            print("Thank you for using School Management System!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
