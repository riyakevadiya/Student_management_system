import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "data", "students.txt")


def save_students(students):
    with open(FILE_NAME, "w") as file:

        for student in students:

            marks = student.get("marks", {})

            line = (
                student["id"] + "|" +
                student["name"] + "|" +
                str(student["age"]) + "|" +
                student["gender"] + "|" +
                student["city"] + "|" +
                student["course"] + "|" +
                str(marks.get("Python", "")) + "|" +
                str(marks.get("Database", "")) + "|" +
                str(marks.get("Computer", "")) + "|" +
                str(marks.get("English", "")) + "|" +
                str(marks.get("Mathematics", "")) + "\n"
            )

            file.write(line)

    print("Data saved successfully!")


def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:

            for line in file:
                line = line.strip()

                if line == "":
                    continue

                data = line.split("|")

                student = {
                    "id": data[0],
                    "name": data[1],
                    "age": int(data[2]),
                    "gender": data[3],
                    "city": data[4],
                    "course": data[5]
                }

                # Load marks if they exist
                if len(data) >= 11 and all(
                    data[i] != "" for i in range(6, 11)
                ):
                    student["marks"] = {
                        "Python": int(data[6]),
                        "Database": int(data[7]),
                        "Computer": int(data[8]),
                        "English": int(data[9]),
                        "Mathematics": int(data[10])
                    }

                students.append(student)

        print("Data loaded successfully!")

    except FileNotFoundError:
        print("No saved data found.")

    return students
