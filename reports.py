from result import subjects, calculate_result, check_pass_fail

#TASK 11 — Student Result Report
def student_result_report(students):
    print("\nSTUDENT RESULT REPORT")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            if "marks" not in student:
                print("Marks have not been entered for this student.")
                return

            total, percentage, grade = calculate_result(student["marks"])
            result = check_pass_fail(student["marks"], percentage)

            print("\n" + "=" * 40)
            print("          STUDENT RESULT")
            print("=" * 40)

            print("Student ID   :", student["id"])
            print("Student Name :", student["name"])
            print("Course       :", student["course"])
            print("City         :", student["city"])

            print("-" * 40)

            for subject in subjects:
                print(subject, ":", student["marks"][subject])

            print("-" * 40)

            print("Total        :", total, "/ 500")
            print("Percentage   :", format(percentage, ".2f") + "%")
            print("Grade        :", grade)
            print("Result       :", result)

            print("=" * 40)

            return

    print("Student not found.")

#TASK 12 — Class Result Analysis
def class_result_analysis(students):
    print("\nCLASS RESULT ANALYSIS")

    total_students = 0
    total_percentage = 0
    highest_percentage = 0
    lowest_percentage = 100
    passed_students = 0
    failed_students = 0

    for student in students:

        if "marks" not in student:
            continue

        total, percentage, grade = calculate_result(student["marks"])

        result = check_pass_fail(student["marks"], percentage)

        total_students = total_students + 1
        total_percentage = total_percentage + percentage

        if percentage > highest_percentage:
            highest_percentage = percentage

        if percentage < lowest_percentage:
            lowest_percentage = percentage

        if result == "PASS":
            passed_students = passed_students + 1
        else:
            failed_students = failed_students + 1

    if total_students == 0:
        print("No student results available.")
        return

    class_average = total_percentage / total_students

    print("\nCLASS REPORT")
    print("-" * 40)
    print("Total Students      :", total_students)
    print("Passed Students     :", passed_students)
    print("Failed Students     :", failed_students)
    print("Highest Percentage  :", format(highest_percentage, ".2f") + "%")
    print("Lowest Percentage   :", format(lowest_percentage, ".2f") + "%")
    print("Class Average       :", format(class_average, ".2f") + "%")
    print("-" * 40)

#TASK 13 — Student Ranking
def student_ranking(students):
    print("\nSTUDENT RANKING")

    ranked_students = []

    for student in students:

        if "marks" in student:
            total, percentage, grade = calculate_result(student["marks"])

            ranked_students.append({
                "name": student["name"],
                "percentage": percentage
            })

    ranked_students.sort(key=lambda student: student["percentage"], reverse=True)

    if len(ranked_students) == 0:
        print("No student results available.")
        return

    print("-" * 40)
    print("Rank\tName\tPercentage")
    print("-" * 40)

    rank = 1

    for student in ranked_students:
        print(
            rank,
            "\t",
            student["name"],
            "\t",
            format(student["percentage"], ".2f") + "%"
        )

        rank = rank + 1

    print("-" * 40)

#TASK 16 — Sets for Summary
def show_unique_data(students):
    print('\nCITY')
    cities = set()

    for student in students:
        cities.add(student['city'])

    for city in cities:
        print(city)

    print('\nCOURSE')

    courses = set()

    for student in students:
        courses.add(student['course'])

    for course in courses:
        print(course)