
# School Management System

A simple console-based School Management System developed using Python and SQLite. This application allows users to manage student records and their academic marks. It supports basic CRUD operations (Create, Read, Update, Delete) and calculates student results based on subject-wise marks.

## Features

- Add new students
- View all students
- Search students by ID
- Update student information
- Delete student records
- Add and update subject-wise marks
- Calculate total marks and percentage
- Store data permanently using SQLite

## Project Structure

school_management/
│
├── main.py          # Application entry point
├── database.py      # Database connection and table creation
├── student.py       # Student and marks management
├── school.db        # SQLite database (auto-generated)
└── README.md        # Project documentation

## Requirements

- Python 3.8 or higher
- SQLite3 (included with Python)

No external Python packages are required.

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd school_management
```

### 3. Run the application

```bash
python main.py
```

The application automatically creates the SQLite database (`school.db`) and required tables when it runs for the first time.

## Usage

After running the application, a menu will appear:

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Add Student Marks
7. Calculate Result
8. Exit

Enter the corresponding number to perform an operation.

## Database

The application uses SQLite with two tables:

- **students:** Stores student ID, name, age, grade, and address.
- **marks:** Stores student-wise subject names and marks.

All records are stored locally in `school.db`.

## License

This project is free to use for learning and educational purposes.
