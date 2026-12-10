# 🎓 Student Management System

A Python-based **Student Management System** developed using **Tkinter and MySQL** to manage student information, academic marks, results, and class performance through a graphical user interface.

## 📌 Project Overview

The Student Management System is designed to simplify student record management and academic result processing. It provides an interactive desktop application where users can add, view, search, update, and delete student records, enter subject-wise marks, generate results, and analyze overall class performance.

The project uses Python for application logic, Tkinter for the graphical user interface, and MySQL for database management.

## ✨ Features

### 👨‍🎓 Student Management
- Add new student records.
- View all registered students.
- Search students by ID, name, city, or course.
- Update existing student information.
- Delete student records.
- Validate student details before saving.

### 📚 Marks & Result Management
- Enter marks for five subjects:
  - Python
  - Database
  - Computer
  - English
  - Mathematics
- Calculate total marks and percentage.
- Automatically generate grades.
- Determine PASS or FAIL status.
- Generate individual student result reports.

### 📊 Academic Performance Analysis
- Generate class performance reports.
- Calculate class average percentage.
- Identify highest and lowest percentages.
- Display the number of passed and failed students.
- Rank students based on their percentage.
- Display unique cities and courses.

### 🖥️ Graphical User Interface
- Interactive dashboard developed using Tkinter.
- Separate windows for different operations.
- Structured student information tables.
- User-friendly forms and navigation.
- Consistent interface styling.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical User Interface |
| MySQL | Database management |
| MySQL Connector | Python-MySQL connectivity |
| SQL | Database operations |
| VS Code | Development environment |

## 📂 Project Structure

```text
Student_management_system/
│
├── database.py
├── file_manager.py
├── gui.py
├── main.py
├── reports.py
├── result.py
├── student.py
├── validators.py
│
├── mysql workbench data.sql
├── requirements.txt
├── .gitignore
│
└── data/
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/riyakavadiya/Student_management_system.git
```

### 2. Navigate to the Project Directory

```bash
cd Student_management_system
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database

- Install and start MySQL Server.
- Open MySQL Workbench.
- Create a database named `student_management`.
- Create the `students` table with the required columns.
- Refer to `mysql workbench data.sql` for the database schema.

**Note:** The CREATE DATABASE and CREATE TABLE statements in the provided SQL file are commented out. Uncomment and execute the relevant statements when setting up a new database.

### 5. Configure Database Connection

Make sure the MySQL connection settings in `database.py` match your local MySQL configuration.

### 6. Run the Application

To launch the graphical application:

```bash
python gui.py
```

To run the console-based version:

```bash
python main.py
```

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and modular code organization.
- Object-oriented GUI development concepts using Tkinter.
- MySQL database connectivity and SQL queries.
- CRUD operations.
- Data validation and exception handling.
- Working with dictionaries, lists, loops, and functions.
- Generating academic reports and analyzing student performance.

## 👩‍💻 Author

**Riya Kevadiya**

GitHub: [@riyakavadiya](https://github.com/riyakavadiya)

---

⭐ If you find this project useful, consider giving it a star!
