#TASK 3 — Validate Student Data
def check_age(age):
    if age < 5 or age > 20:
        return False
    return True

def check_name(name):
    if name.strip() == "":
        return False
    return True

def check_course(course):
    allowed_courses = ["Python", "Database", "Computer"]

    if course not in allowed_courses:
        return False
    return True

def check_id(student_id,students):
    for student in students:
        if student['id'] == student_id:
            return False
    return True