from database import update_marks

subjects = ("Python", "Database", "Computer", "English", "Mathematics")

#TASK 8 — Add Marks
def add_marks(students):
    print("\nENTER MARKS")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            if "marks" in student:
                print("Marks have already been entered for this student.")
                return

            marks = {}

            for subject in subjects:
                while True:
                    mark = input("Enter marks for " + subject + ": ")

                    try:
                        mark = int(mark)

                        if 0 <= mark <= 100:
                            marks[subject] = mark
                            break
                        else:
                            print("Marks must be between 0 and 100.")

                    except ValueError:
                        print("Marks must be a number.")

            student["marks"] = marks
            update_marks(student_id, marks)
            print("Marks added successfully!")
            return

    print("Student not found.")

#TASK 9 — Calculate Result
def calculate_result(marks):
    total = 0

    for subject in subjects:
        total = total + marks[subject]

    percentage = total / 5

    if percentage >= 90:
        grade = 'A+'
    elif percentage >= 80:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade ='C'
    elif percentage >= 50:
        grade = 'D'
    else:
        grade = 'F'

    return total,percentage,grade

#to generate result
def generate_result(students):
    print("\nGENERATE RESULT")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            if "marks" not in student:
                print("Marks have not been entered for this student.")
                return

            total, percentage, grade = calculate_result(student["marks"])
            result = check_pass_fail(student['marks'],percentage)

            print("\nSTUDENT RESULT")
            print("Student ID :", student["id"])
            print("Student Name :", student["name"])
            print("Course :", student["course"])
            print("City :", student["city"])

            for subject in subjects:
                print(subject, ":", student["marks"][subject])

            print("Total :", total, "/ 500")
            print("Percentage :", format(percentage, ".2f") + "%")
            print("Grade :", grade)
            print("Result :", result)
            
            return

    print("Student not found.")


#TASK 10 — Pass / Fail
def check_pass_fail(marks,percentage):
    for subject in subjects:
        if marks[subject]<35:
            return 'FAIL'

    if percentage < 40:
        return 'FAIL'
    return 'PASS'