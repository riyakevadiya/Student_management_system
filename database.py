import mysql.connector


def connect_database():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Admin@123",
        database="student_management"
    )

    return connection


def insert_student(student):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
        INSERT INTO students
        (id, name, age, gender, city, course)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        student["id"],
        student["name"],
        student["age"],
        student["gender"],
        student["city"],
        student["course"]
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()


def get_students():
    connection = connect_database()
    cursor = connection.cursor()

    query = "SELECT * FROM students"

    cursor.execute(query)

    rows = cursor.fetchall()

    students = []

    for row in rows:
        student = {
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "gender": row[3],
            "city": row[4],
            "course": row[5]
        }

        if all(row[i] is not None for i in range(6, 11)):
            student["marks"] = {
                "Python": row[6],
                "Database": row[7],
                "Computer": row[8],
                "English": row[9],
                "Mathematics": row[10]
            }

        students.append(student)

    cursor.close()
    connection.close()

    return students


def update_student(student_id, field, value):
    connection = connect_database()
    cursor = connection.cursor()

    query = f"UPDATE students SET {field} = %s WHERE id = %s"

    cursor.execute(query, (value, student_id))

    connection.commit()

    cursor.close()
    connection.close()


def delete_student(student_id):
    connection = connect_database()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    connection.commit()

    cursor.close()
    connection.close()


def update_marks(student_id, marks):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET
            python_marks = %s,
            database_marks = %s,
            computer_marks = %s,
            english_marks = %s,
            mathematics_marks = %s
        WHERE id = %s
    """

    values = (
        marks["Python"],
        marks["Database"],
        marks["Computer"],
        marks["English"],
        marks["Mathematics"],
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()