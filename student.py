from validators import check_age, check_name, check_course, check_id
from file_manager import save_students
from database import insert_student, get_students, update_student as db_update_student, delete_student as db_delete_student

students = []

#TASK 2 — Add Student
def add_students():
    student_id = input('Enter student ID: ').strip()
    if student_id == "":
        print("Student ID cannot be empty.")
        return

    if not check_id(student_id, students):
        print('Student ID already exists.')
        return
    name = input('Enter student name: ').strip()
    if not check_name(name):
        print('Name cannot be empty.')
        return
    age = input('Enter student age: ')
    try:
        age = int(age)
    except ValueError:
        print('Age must be a number.')
        return
    if not check_age(age):
        print('Age must be between 5 and 20.')
        return
    gender = input('Enter student gender:').strip()
    if gender == "":
            print("Gender cannot be empty.")
            return
    
    city = input('Enter student city: ').strip()
    if city == "":
            print("City cannot be empty.")
            return
    
    course = input('Enter student course: ')
    if not check_course(course):
        print('Invalid course.')
        print('Allowed courses are: Python, Database, Computer.')
        return

    student = {
        'id':student_id,
        'name':name,
        'age':age,
        'gender':gender,
        'city':city,
        'course':course
    }
    students.append(student)
    insert_student(student)
    save_students(students)

    print('Student added successfully!')

#TASK 4 — Display Students
def view_students():
    students.clear()
    students.extend(get_students())
    print('\nALL STUDENTS')

    if len(students) == 0:
        print('No Students found')
        return
    
    print('-' * 80)
    print('ID\tName\tAge\tGender\tCity\tCourse')
    print('-' * 80)

    for student in students:
        print(student['id'], '\t',
          student['name'], '\t',
          student['age'],'\t',
          student['gender'],'\t',
          student['city'],'\t',
          student['course'])
        print('-' * 80) 

#TASK 5 — Search Student
def search_student():
    print('\nSEARCH STUDENT')

    search = input('Enter ID, Name, City or Course: ').strip()

    if search == "":
        print("Search cannot be empty.")
        return

    found = False

    for student in students:
        if(
            search.lower() in student['id'].lower()
            or search.lower() in student['name'].lower()
            or search.lower() in student['city'].lower()
            or search.lower() in student['course'].lower()
        ):
            print('\nStudent Found')
            print('ID:' ,student['id'])
            print('Name:' ,student['name'])
            print('Age:' ,student['age'])
            print('Gender:' ,student['gender'])
            print('City:' ,student['city'])
            print('Course:' ,student['course'])

            found = True

    if found == False:
        print('No student found.')

#TASK 6 — Update Student
def update_student():
    print("\nUPDATE STUDENT")

    student_id = input("Enter Student ID to update: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. City")
            print("5. Course")

            choice = input("What do you want to update? ")

            if choice == "1":
                new_name = input("Enter new name: ")

                if check_name(new_name):
                    student["name"] = new_name
                    db_update_student(student_id, "name", new_name)
                    save_students(students)
                    print("Name updated successfully!")
                else:
                    print("Name cannot be empty.")

            elif choice == "2":
                new_age = input("Enter new age: ")

                try:
                    new_age = int(new_age)

                    if check_age(new_age):
                        student["age"] = new_age
                        db_update_student(student_id, "age", new_age)
                        save_students(students)
                        print("Age updated successfully!")
                    else:
                        print("Age must be between 5 and 20.")

                except ValueError:
                    print("Age must be a number.")

            elif choice == "3":
                new_gender = input("Enter new gender: ")
                student["gender"] = new_gender
                db_update_student(student_id, "gender", new_gender)
                save_students(students)
                print("Gender updated successfully!")

            elif choice == "4":
                new_city = input("Enter new city: ")
                student["city"] = new_city
                db_update_student(student_id, "city", new_city)
                save_students(students)
                print("City updated successfully!")

            elif choice == "5":
                new_course = input("Enter new course: ")

                if check_course(new_course):
                    student["course"] = new_course
                    db_update_student(student_id, "course", new_course)
                    save_students(students)
                    print("Course updated successfully!")
                else:
                    print("Invalid course.")
                    print("Allowed courses: Python, Database, Computer.")

            else:
                print("Invalid choice.")

            return

    print("Student not found.")

#TASK 7 — Delete Student
def delete_student():
    students.clear()
    students.extend(get_students())
    print("\nDELETE STUDENT")

    student_id = input("Enter Student ID to delete: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found")
            print("Name:", student["name"])
            print("City:", student["city"])
            print("Course:", student["course"])

            confirm = input("Are you sure you want to delete this student? (yes/no): ")

            if confirm.lower() == "yes":
                students.remove(student)
                db_delete_student(student_id)
                save_students(students)
                print("Student deleted successfully!")
            else:
                print("Student was not deleted.")

            return

    print("Student not found.")