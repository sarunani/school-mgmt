
from database import create_tables

from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student,
    add_marks,
    calculate_result
)


def main():
    # Create database tables
    create_tables()

    while True:
        print("""
========================================
         SCHOOL MANAGEMENT SYSTEM
========================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Add Student Marks
7. Calculate Result
8. Exit

========================================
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
