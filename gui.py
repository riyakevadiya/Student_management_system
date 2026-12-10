import tkinter as tk
from tkinter import ttk, messagebox
from database import get_students, insert_student, update_student as db_update_student, delete_student as db_delete_student, update_marks
from validators import check_age, check_name, check_course, check_id
from result import subjects, calculate_result, check_pass_fail

# UI COLORS
BG_COLOR = "#F4F7FB"
CARD_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#1F4E79"
BUTTON_COLOR = "#2E75B6"
TEXT_COLOR = "#1F2937"

def view_students():
    students = get_students()

    window = tk.Toplevel()
    window.title("All Students")
    window.geometry("950x600")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="ALL STUDENTS",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="STUDENT INFORMATION",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- TABLE FRAME ----------------

    table_frame = tk.Frame(
        window,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=10
    )

    columns = (
        "ID",
        "Name",
        "Age",
        "Gender",
        "City",
        "Course"
    )

    # ---------------- TABLE ----------------

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )

    # ---------------- HEADINGS ----------------

    for column in columns:
        table.heading(
            column,
            text=column.upper()
        )

    # ---------------- COLUMN WIDTHS ----------------

    table.column(
        "ID",
        width=120,
        anchor="center"
    )

    table.column(
        "Name",
        width=180,
        anchor="center"
    )

    table.column(
        "Age",
        width=100,
        anchor="center"
    )

    table.column(
        "Gender",
        width=120,
        anchor="center"
    )

    table.column(
        "City",
        width=180,
        anchor="center"
    )

    table.column(
        "Course",
        width=180,
        anchor="center"
    )

    # ---------------- TABLE STYLE ----------------

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        font=("Arial", 11),
        rowheight=35,
        background="white",
        foreground="black"
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 11, "bold"),
        background="#1F4E78",
        foreground="white",
        padding=10
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#D6EAF8")
        ],
        foreground=[
            ("selected", "black")
        ]
    )

    # ---------------- SCROLLBAR ----------------

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    # ---------------- NO DATA ----------------

    if len(students) == 0:
        messagebox.showinfo(
            "No Students",
            "No students found in the database."
        )
        return

    # ---------------- INSERT STUDENTS ----------------

    for student in students:

        table.insert(
            "",
            "end",
            values=(
                student["id"],
                student["name"],
                student["age"],
                student["gender"],
                student["city"],
                student["course"]
            )
        )

def add_student():
    window = tk.Toplevel()
    window.title("Add Student")
    window.geometry("600x650")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="ADD STUDENT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="ENTER STUDENT DETAILS",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- FORM CARD ----------------

    form_frame = tk.Frame(
        window,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )
    form_frame.pack(
        padx=60,
        pady=10,
        fill="x"
    )

    # ---------------- LABEL + ENTRY STYLE ----------------

    label_font = ("Arial", 11, "bold")

    # Student ID
    tk.Label(
        form_frame,
        text="Student ID",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=0,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    id_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    id_entry.grid(
        row=0,
        column=1,
        padx=20,
        pady=12
    )

    # Name
    tk.Label(
        form_frame,
        text="Name",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=1,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    name_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    name_entry.grid(
        row=1,
        column=1,
        padx=20,
        pady=12
    )

    # Age
    tk.Label(
        form_frame,
        text="Age",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=2,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    age_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    age_entry.grid(
        row=2,
        column=1,
        padx=20,
        pady=12
    )

    # Gender
    tk.Label(
        form_frame,
        text="Gender",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=3,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    gender_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    gender_entry.grid(
        row=3,
        column=1,
        padx=20,
        pady=12
    )

    # City
    tk.Label(
        form_frame,
        text="City",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=4,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    city_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    city_entry.grid(
        row=4,
        column=1,
        padx=20,
        pady=12
    )

    # Course
    tk.Label(
        form_frame,
        text="Course",
        font=label_font,
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=5,
        column=0,
        padx=20,
        pady=12,
        sticky="w"
    )

    course_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11)
    )
    course_entry.grid(
        row=5,
        column=1,
        padx=20,
        pady=12
    )

    # ---------------- SAVE LOGIC ----------------

    def save_student():

        student_id = id_entry.get().strip()
        name = name_entry.get().strip()
        age_text = age_entry.get().strip()
        gender = gender_entry.get().strip()
        city = city_entry.get().strip()
        course = course_entry.get().strip()

        if student_id == "":
            messagebox.showerror(
                "Error",
                "Student ID cannot be empty."
            )
            return

        if name == "" or not check_name(name):
            messagebox.showerror(
                "Error",
                "Name cannot be empty."
            )
            return

        try:
            age = int(age_text)
        except ValueError:
            messagebox.showerror(
                "Error",
                "Age must be a number."
            )
            return

        if not check_age(age):
            messagebox.showerror(
                "Error",
                "Age must be between 5 and 20."
            )
            return

        if gender == "":
            messagebox.showerror(
                "Error",
                "Gender cannot be empty."
            )
            return

        if city == "":
            messagebox.showerror(
                "Error",
                "City cannot be empty."
            )
            return

        if not check_course(course):
            messagebox.showerror(
                "Error",
                "Course must be Python, Database or Computer."
            )
            return

        existing_students = get_students()

        if not check_id(student_id, existing_students):
            messagebox.showerror(
                "Error",
                "Student ID already exists."
            )
            return

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "gender": gender,
            "city": city,
            "course": course
        }

        insert_student(student)

        messagebox.showinfo(
            "Success",
            "Student added successfully!"
        )

        window.destroy()

    # ---------------- ENTER KEY NAVIGATION ----------------

    id_entry.bind(
        "<Return>",
        lambda event: name_entry.focus_set()
    )

    name_entry.bind(
        "<Return>",
        lambda event: age_entry.focus_set()
    )

    age_entry.bind(
        "<Return>",
        lambda event: gender_entry.focus_set()
    )

    gender_entry.bind(
        "<Return>",
        lambda event: city_entry.focus_set()
    )

    city_entry.bind(
        "<Return>",
        lambda event: course_entry.focus_set()
    )

    course_entry.bind(
        "<Return>",
        lambda event: save_student()
    )

    # ---------------- SAVE BUTTON ----------------

    save_button = tk.Button(
        window,
        text="SAVE STUDENT",
        font=("Arial", 11, "bold"),
        bg="#1F4E78",
        fg="white",
        activebackground="#163A5C",
        activeforeground="white",
        width=20,
        height=2,
        relief="flat",
        cursor="hand2",
        command=save_student
    )

    save_button.pack(
        pady=25
    )

    # Start from Student ID
    id_entry.focus_set()


def search_student():
    window = tk.Toplevel()
    window.title("Search Student")
    window.geometry("950x600")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="SEARCH STUDENT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="SEARCH STUDENT RECORDS",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- SEARCH FRAME ----------------

    search_frame = tk.Frame(
        window,
        bg="white"
    )
    search_frame.pack(pady=5)

    tk.Label(
        search_frame,
        text="Search:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=0,
        column=0,
        padx=10,
        pady=10
    )

    search_entry = tk.Entry(
        search_frame,
        width=40,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    search_entry.grid(
        row=0,
        column=1,
        padx=10,
        pady=10
    )

    # ---------------- SEARCH BUTTON ----------------

    search_button = tk.Button(
        search_frame,
        text="Search",
        width=12,
        height=1,
        font=("Arial", 10, "bold"),
        bg="#2E75B6",
        fg="white",
        activebackground="#1F4E78",
        activeforeground="white",
        relief="flat",
        cursor="hand2"
    )
    search_button.grid(
        row=0,
        column=2,
        padx=10,
        pady=10
    )

    # ---------------- TABLE FRAME ----------------

    table_frame = tk.Frame(
        window,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=15
    )

    columns = (
        "ID",
        "Name",
        "Age",
        "Gender",
        "City",
        "Course"
    )

    # ---------------- TABLE ----------------

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )

    # ---------------- TABLE HEADINGS ----------------

    table.heading(
        "ID",
        text="STUDENT ID"
    )

    table.heading(
        "Name",
        text="NAME"
    )

    table.heading(
        "Age",
        text="AGE"
    )

    table.heading(
        "Gender",
        text="GENDER"
    )

    table.heading(
        "City",
        text="CITY"
    )

    table.heading(
        "Course",
        text="COURSE"
    )

    # ---------------- COLUMN WIDTHS ----------------

    table.column(
        "ID",
        width=130,
        anchor="center"
    )

    table.column(
        "Name",
        width=180,
        anchor="center"
    )

    table.column(
        "Age",
        width=100,
        anchor="center"
    )

    table.column(
        "Gender",
        width=130,
        anchor="center"
    )

    table.column(
        "City",
        width=180,
        anchor="center"
    )

    table.column(
        "Course",
        width=180,
        anchor="center"
    )

    # ---------------- TABLE STYLE ----------------

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        font=("Arial", 11),
        rowheight=35,
        background="white",
        foreground="black",
        fieldbackground="white"
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 11, "bold"),
        background="#1F4E78",
        foreground="white",
        padding=10
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#D6EAF8")
        ],
        foreground=[
            ("selected", "black")
        ]
    )

    # ---------------- SCROLLBAR ----------------

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    # ---------------- SEARCH FUNCTION ----------------

    def search():
        search_text = search_entry.get().strip().lower()

        # Clear old results
        for item in table.get_children():
            table.delete(item)

        if search_text == "":
            messagebox.showerror(
                "Error",
                "Please enter something to search."
            )
            return

        students = get_students()

        found = False

        for student in students:

            if (
                search_text in student["id"].lower()
                or search_text in student["name"].lower()
                or search_text in student["city"].lower()
                or search_text in student["course"].lower()
            ):

                table.insert(
                    "",
                    "end",
                    values=(
                        student["id"],
                        student["name"],
                        student["age"],
                        student["gender"],
                        student["city"],
                        student["course"]
                    )
                )

                found = True

        if not found:
            messagebox.showinfo(
                "Search Result",
                "No student found."
            )

    # Connect button to search function
    search_button.configure(
        command=search
    )

    # Press Enter to search
    search_entry.bind(
        "<Return>",
        lambda event: search()
    )

    # Put cursor in search box automatically
    search_entry.focus_set()



def update_student():
    window = tk.Toplevel()
    window.title("Update Student")
    window.geometry("600x700")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="UPDATE STUDENT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="UPDATE STUDENT INFORMATION",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- FORM FRAME ----------------

    form_frame = tk.Frame(
        window,
        bg="white"
    )
    form_frame.pack(pady=5)

    # ---------------- STUDENT ID ----------------

    tk.Label(
        form_frame,
        text="Student ID:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=0,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    id_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    id_entry.grid(
        row=0,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- NAME ----------------

    tk.Label(
        form_frame,
        text="Name:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=1,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    name_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    name_entry.grid(
        row=1,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- AGE ----------------

    tk.Label(
        form_frame,
        text="Age:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=2,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    age_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    age_entry.grid(
        row=2,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- GENDER ----------------

    tk.Label(
        form_frame,
        text="Gender:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=3,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    gender_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    gender_entry.grid(
        row=3,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- CITY ----------------

    tk.Label(
        form_frame,
        text="City:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=4,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    city_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    city_entry.grid(
        row=4,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- COURSE ----------------

    tk.Label(
        form_frame,
        text="Course:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=5,
        column=0,
        padx=15,
        pady=10,
        sticky="w"
    )

    course_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    course_entry.grid(
        row=5,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- LOAD STUDENT ----------------

    def load_student():

        student_id = id_entry.get().strip()

        students = get_students()

        for student in students:

            if student["id"] == student_id:

                name_entry.delete(0, tk.END)
                name_entry.insert(0, student["name"])

                age_entry.delete(0, tk.END)
                age_entry.insert(0, student["age"])

                gender_entry.delete(0, tk.END)
                gender_entry.insert(0, student["gender"])

                city_entry.delete(0, tk.END)
                city_entry.insert(0, student["city"])

                course_entry.delete(0, tk.END)
                course_entry.insert(0, student["course"])

                return

        messagebox.showerror(
            "Error",
            "Student not found."
        )

    # ---------------- SAVE CHANGES ----------------

    def save_changes():

        student_id = id_entry.get().strip()
        name = name_entry.get().strip()
        age_text = age_entry.get().strip()
        gender = gender_entry.get().strip()
        city = city_entry.get().strip()
        course = course_entry.get().strip()

        students = get_students()

        if student_id == "":
            messagebox.showerror(
                "Error",
                "Please enter Student ID."
            )
            return

        student_found = False

        for student in students:

            if student["id"] == student_id:
                student_found = True
                break

        if not student_found:
            messagebox.showerror(
                "Error",
                "Student not found."
            )
            return

        if name == "" or not check_name(name):
            messagebox.showerror(
                "Error",
                "Name cannot be empty."
            )
            return

        try:
            age = int(age_text)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Age must be a number."
            )
            return

        if not check_age(age):
            messagebox.showerror(
                "Error",
                "Age must be between 5 and 20."
            )
            return

        if gender == "":
            messagebox.showerror(
                "Error",
                "Gender cannot be empty."
            )
            return

        if city == "":
            messagebox.showerror(
                "Error",
                "City cannot be empty."
            )
            return

        if not check_course(course):
            messagebox.showerror(
                "Error",
                "Course must be Python, Database or Computer."
            )
            return

        # Update database

        db_update_student(
            student_id,
            "name",
            name
        )

        db_update_student(
            student_id,
            "age",
            age
        )

        db_update_student(
            student_id,
            "gender",
            gender
        )

        db_update_student(
            student_id,
            "city",
            city
        )

        db_update_student(
            student_id,
            "course",
            course
        )

        messagebox.showinfo(
            "Success",
            "Student updated successfully!"
        )

        window.destroy()

    # ---------------- BUTTON FRAME ----------------

    button_frame = tk.Frame(
        window,
        bg="white"
    )
    button_frame.pack(pady=20)

    load_button = tk.Button(
        button_frame,
        text="Load Student",
        width=18,
        height=2,
        font=("Arial", 10, "bold"),
        bg="#2E75B6",
        fg="white",
        activebackground="#1F4E78",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=load_student
    )
    load_button.grid(
        row=0,
        column=0,
        padx=10
    )

    save_button = tk.Button(
        button_frame,
        text="Save Changes",
        width=18,
        height=2,
        font=("Arial", 10, "bold"),
        bg="#1F4E78",
        fg="white",
        activebackground="#2E75B6",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=save_changes
    )
    save_button.grid(
        row=0,
        column=1,
        padx=10
    )

    # ---------------- ENTER KEY ----------------

    id_entry.bind(
        "<Return>",
        lambda event: load_student()
    )

    id_entry.focus_set()




def delete_student():
    window = tk.Toplevel()
    window.title("Delete Student")
    window.geometry("600x500")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="DELETE STUDENT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="DELETE STUDENT RECORD",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- FORM FRAME ----------------

    form_frame = tk.Frame(
        window,
        bg="white"
    )
    form_frame.pack(pady=5)

    tk.Label(
        form_frame,
        text="Student ID:",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=0,
        column=0,
        padx=15,
        pady=10
    )

    id_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    id_entry.grid(
        row=0,
        column=1,
        padx=15,
        pady=10
    )

    # ---------------- STUDENT DETAILS ----------------

    details_frame = tk.Frame(
        window,
        bg="#F4F8FB",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )
    details_frame.pack(
        padx=60,
        pady=15,
        fill="x"
    )

    tk.Label(
        details_frame,
        text="STUDENT DETAILS",
        font=("Arial", 13, "bold"),
        bg="#F4F8FB",
        fg="#1F4E78"
    ).pack(pady=10)

    student_label = tk.Label(
        details_frame,
        text="Enter a Student ID and click Load Student.",
        font=("Arial", 11),
        bg="#F4F8FB",
        fg="black",
        justify="left"
    )
    student_label.pack(
        pady=10
    )

    # ---------------- LOAD STUDENT ----------------

    def load_student():

        student_id = id_entry.get().strip()

        if student_id == "":
            messagebox.showerror(
                "Error",
                "Please enter Student ID."
            )
            return

        students = get_students()

        for student in students:

            if student["id"] == student_id:

                student_label.config(
                    text=
                    "Name: " + student["name"] +
                    "\nCity: " + student["city"] +
                    "\nCourse: " + student["course"]
                )

                delete_button.config(
                    state="normal"
                )

                return

        student_label.config(
            text="Enter a Student ID and click Load Student."
        )

        messagebox.showerror(
            "Error",
            "Student not found."
        )

    # ---------------- DELETE ----------------

    def delete():

        student_id = id_entry.get().strip()

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this student?"
        )

        if confirm:

            db_delete_student(student_id)

            messagebox.showinfo(
                "Success",
                "Student deleted successfully!"
            )

            window.destroy()

    # ---------------- BUTTON FRAME ----------------

    button_frame = tk.Frame(
        window,
        bg="white"
    )
    button_frame.pack(
        pady=15
    )

    load_button = tk.Button(
        button_frame,
        text="Load Student",
        width=18,
        height=2,
        font=("Arial", 10, "bold"),
        bg="#2E75B6",
        fg="white",
        activebackground="#1F4E78",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=load_student
    )
    load_button.grid(
        row=0,
        column=0,
        padx=10
    )

    delete_button = tk.Button(
        button_frame,
        text="Delete Student",
        width=18,
        height=2,
        font=("Arial", 10, "bold"),
        bg="#1F4E78",
        fg="white",
        activebackground="#2E75B6",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=delete,
        state="disabled"
    )
    delete_button.grid(
        row=0,
        column=1,
        padx=10
    )

    # ---------------- ENTER KEY ----------------

    id_entry.bind(
        "<Return>",
        lambda event: load_student()
    )

    id_entry.focus_set()



def enter_marks():
    window = tk.Toplevel()
    window.title("Enter Marks")
    window.geometry("650x650")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="ENTER MARKS",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="STUDENT MARKS ENTRY",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- FORM FRAME ----------------

    form_frame = tk.Frame(
        window,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )
    form_frame.pack(
        padx=70,
        pady=10,
        fill="x"
    )

    # ---------------- STUDENT ID ----------------

    tk.Label(
        form_frame,
        text="Student ID",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1F4E78"
    ).grid(
        row=0,
        column=0,
        padx=20,
        pady=15,
        sticky="w"
    )

    id_entry = tk.Entry(
        form_frame,
        width=32,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    id_entry.grid(
        row=0,
        column=1,
        padx=20,
        pady=15
    )

    # ---------------- MARK ENTRIES ----------------

    entries = {}

    for index, subject in enumerate(subjects, start=1):

        tk.Label(
            form_frame,
            text=subject,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#1F4E78"
        ).grid(
            row=index,
            column=0,
            padx=20,
            pady=10,
            sticky="w"
        )

        entry = tk.Entry(
            form_frame,
            width=32,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        entry.grid(
            row=index,
            column=1,
            padx=20,
            pady=10
        )

        entries[subject] = entry

    # ---------------- SAVE MARKS ----------------

    def save_marks():

        student_id = id_entry.get().strip()

        if student_id == "":
            messagebox.showerror(
                "Error",
                "Please enter Student ID."
            )
            return

        students = get_students()

        student_found = False

        for student in students:
            if student["id"] == student_id:
                student_found = True
                break

        if not student_found:
            messagebox.showerror(
                "Error",
                "Student not found."
            )
            return

        marks = {}

        for subject in subjects:

            mark_text = entries[subject].get().strip()

            try:
                mark = int(mark_text)
            except ValueError:
                messagebox.showerror(
                    "Error",
                    subject + " marks must be a number."
                )
                return

            if mark < 0 or mark > 100:
                messagebox.showerror(
                    "Error",
                    subject + " marks must be between 0 and 100."
                )
                return

            marks[subject] = mark

        update_marks(student_id, marks)

        messagebox.showinfo(
            "Success",
            "Marks added successfully!"
        )

        window.destroy()

    # ---------------- BUTTON ----------------

    save_button = tk.Button(
        window,
        text="SAVE MARKS",
        font=("Arial", 11, "bold"),
        bg="#1F4E78",
        fg="white",
        activebackground="#163A5C",
        activeforeground="white",
        width=20,
        height=2,
        relief="flat",
        cursor="hand2",
        command=save_marks
    )
    save_button.pack(pady=20)

    # ---------------- ENTER KEY NAVIGATION ----------------

    id_entry.bind(
        "<Return>",
        lambda event: entries[subjects[0]].focus_set()
    )

    for index, subject in enumerate(subjects):

        if index < len(subjects) - 1:

            entries[subject].bind(
                "<Return>",
                lambda event,
                next_subject=subjects[index + 1]:
                entries[next_subject].focus_set()
            )

        else:

            entries[subject].bind(
                "<Return>",
                lambda event: save_marks()
            )



def generate_result():
    window = tk.Toplevel()
    window.title("Student Result Report")
    window.geometry("850x800")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="STUDENT RESULT REPORT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=(15, 5))

    # ---------------- STUDENT ID ----------------

    form_frame = tk.Frame(
        window,
        bg="white"
    )
    form_frame.pack(pady=5)

    tk.Label(
        form_frame,
        text="Student ID:",
        font=("Arial", 11, "bold"),
        bg="white"
    ).grid(row=0, column=0, padx=10, pady=8)

    id_entry = tk.Entry(
        form_frame,
        width=25,
        font=("Arial", 11)
    )
    id_entry.grid(row=0, column=1, padx=10, pady=8)

    # ---------------- RESULT AREA ----------------

    result_frame = tk.Frame(
        window,
        bg="white"
    )
    result_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=10
    )

    def show_result():

        student_id = id_entry.get().strip()

        if student_id == "":
            messagebox.showerror(
                "Error",
                "Please enter Student ID."
            )
            return

        students = get_students()

        student = None

        for item in students:
            if item["id"] == student_id:
                student = item
                break

        if student is None:
            messagebox.showerror(
                "Error",
                "Student not found."
            )
            return

        if "marks" not in student:
            messagebox.showerror(
                "Error",
                "Marks have not been entered for this student."
            )
            return

        # KEEPING YOUR ORIGINAL LOGIC

        result = calculate_result(student["marks"])

        status = check_pass_fail(
            student["marks"],
            result[1]
        )

        # Clear previous result

        for widget in result_frame.winfo_children():
            widget.destroy()

        # ---------------- STUDENT DETAILS ----------------

        details_title = tk.Label(
            result_frame,
            text="STUDENT DETAILS",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#1F4E78"
        )
        details_title.pack(pady=(5, 8))

        details_frame = tk.Frame(
            result_frame,
            bg="#EAF2F8",
            bd=1,
            relief="solid"
        )
        details_frame.pack(
            fill="x",
            padx=10
        )

        # Row 1

        tk.Label(
            details_frame,
            text="Student ID",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=0, column=0, sticky="w", padx=20, pady=8)

        tk.Label(
            details_frame,
            text=student["id"],
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=0, column=1, sticky="w", padx=10)

        tk.Label(
            details_frame,
            text="Name",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=0, column=2, sticky="w", padx=20)

        tk.Label(
            details_frame,
            text=student["name"],
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=0, column=3, sticky="w", padx=10)

        # Row 2

        tk.Label(
            details_frame,
            text="Age",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=1, column=0, sticky="w", padx=20, pady=8)

        tk.Label(
            details_frame,
            text=str(student["age"]),
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=1, column=1, sticky="w", padx=10)

        tk.Label(
            details_frame,
            text="Gender",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=1, column=2, sticky="w", padx=20)

        tk.Label(
            details_frame,
            text=student["gender"],
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=1, column=3, sticky="w", padx=10)

        # Row 3

        tk.Label(
            details_frame,
            text="City",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=2, column=0, sticky="w", padx=20, pady=8)

        tk.Label(
            details_frame,
            text=student["city"],
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=2, column=1, sticky="w", padx=10)

        tk.Label(
            details_frame,
            text="Course",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).grid(row=2, column=2, sticky="w", padx=20)

        tk.Label(
            details_frame,
            text=student["course"],
            font=("Arial", 10),
            bg="#EAF2F8"
        ).grid(row=2, column=3, sticky="w", padx=10)

        # ---------------- MARKS ----------------

        marks_title = tk.Label(
            result_frame,
            text="ACADEMIC PERFORMANCE",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#1F4E78"
        )
        marks_title.pack(pady=(15, 8))

        marks_table = ttk.Treeview(
            result_frame,
            columns=("Subject", "Marks"),
            show="headings",
            height=5
        )

        marks_table.heading(
            "Subject",
            text="SUBJECT"
        )

        marks_table.heading(
            "Marks",
            text="MARKS"
        )

        marks_table.column(
            "Subject",
            width=350,
            anchor="center"
        )

        marks_table.column(
            "Marks",
            width=200,
            anchor="center"
        )

        marks_table.pack(
            padx=10,
            fill="x"
        )

        for subject in subjects:
            marks_table.insert(
                "",
                "end",
                values=(
                    subject,
                    str(student["marks"][subject]) + " / 100"
                )
            )

        # ---------------- SUMMARY ----------------

        summary_title = tk.Label(
            result_frame,
            text="RESULT SUMMARY",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#1F4E78"
        )
        summary_title.pack(pady=(15, 8))

        summary_frame = tk.Frame(
            result_frame,
            bg="white"
        )
        summary_frame.pack()

        # TOTAL

        total_frame = tk.Frame(
            summary_frame,
            bg="#EAF2F8",
            bd=1,
            relief="solid",
            padx=25,
            pady=10
        )
        total_frame.grid(
            row=0,
            column=0,
            padx=5
        )

        tk.Label(
            total_frame,
            text="TOTAL",
            font=("Arial", 10, "bold"),
            bg="#EAF2F8"
        ).pack()

        tk.Label(
            total_frame,
            text=str(result[0]) + " / 500",
            font=("Arial", 16, "bold"),
            bg="#EAF2F8",
            fg="#1F4E78"
        ).pack(pady=3)

        # PERCENTAGE

        percentage_frame = tk.Frame(
            summary_frame,
            bg="#E8F6EF",
            bd=1,
            relief="solid",
            padx=25,
            pady=10
        )
        percentage_frame.grid(
            row=0,
            column=1,
            padx=5
        )

        tk.Label(
            percentage_frame,
            text="PERCENTAGE",
            font=("Arial", 10, "bold"),
            bg="#E8F6EF"
        ).pack()

        tk.Label(
            percentage_frame,
            text=str(result[1]) + "%",
            font=("Arial", 16, "bold"),
            bg="#E8F6EF"
        ).pack(pady=3)

        # GRADE

        grade_frame = tk.Frame(
            summary_frame,
            bg="#FFF4D6",
            bd=1,
            relief="solid",
            padx=35,
            pady=10
        )
        grade_frame.grid(
            row=0,
            column=2,
            padx=5
        )

        tk.Label(
            grade_frame,
            text="GRADE",
            font=("Arial", 10, "bold"),
            bg="#FFF4D6"
        ).pack()

        tk.Label(
            grade_frame,
            text=result[2],
            font=("Arial", 16, "bold"),
            bg="#FFF4D6"
        ).pack(pady=3)

        # RESULT

        result_frame_box = tk.Frame(
            summary_frame,
            bg="#E8F6EF",
            bd=1,
            relief="solid",
            padx=30,
            pady=10
        )
        result_frame_box.grid(
            row=0,
            column=3,
            padx=5
        )

        tk.Label(
            result_frame_box,
            text="RESULT",
            font=("Arial", 10, "bold"),
            bg="#E8F6EF"
        ).pack()

        tk.Label(
            result_frame_box,
            text=status,
            font=("Arial", 16, "bold"),
            bg="#E8F6EF",
            fg="#1F4E78"
        ).pack(pady=3)

        # ---------------- FOOTER ----------------

        tk.Label(
            result_frame,
            text="This is a computer generated result.",
            font=("Arial", 9, "italic"),
            bg="white",
            fg="gray"
        ).pack(pady=10)

    # ---------------- BUTTON ----------------

    result_button = tk.Button(
        window,
        text="GENERATE RESULT",
        width=20,
        height=2,
        font=("Arial", 10, "bold"),
        bg="#1F4E78",
        fg="white",
        command=show_result
    )
    result_button.pack(pady=10)

    id_entry.bind(
        "<Return>",
        lambda event: show_result()
    )


def class_report():
    window = tk.Toplevel()
    window.title("Class Report")
    window.geometry("850x650")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="CLASS REPORT",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=(15, 5))

    # ---------------- SECTION TITLE ----------------

    section_title = tk.Label(
        window,
        text="CLASS RESULT ANALYSIS",
        font=("Arial", 17, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    section_title.pack(pady=(20, 15))

    # ---------------- GET DATA ----------------

    students = get_students()

    total_students = 0
    passed_students = 0
    failed_students = 0

    highest_percentage = 0
    lowest_percentage = 100
    total_percentage = 0

    for student in students:

        if "marks" not in student:
            continue

        total_students += 1

        result = calculate_result(student["marks"])

        percentage = result[1]

        status = check_pass_fail(
            student["marks"],
            percentage
        )

        total_percentage += percentage

        if percentage > highest_percentage:
            highest_percentage = percentage

        if percentage < lowest_percentage:
            lowest_percentage = percentage

        if status == "PASS":
            passed_students += 1
        else:
            failed_students += 1

    if total_students > 0:
        class_average = total_percentage / total_students
    else:
        class_average = 0
        highest_percentage = 0
        lowest_percentage = 0

    # ---------------- STATISTICS CARDS ----------------

    cards_frame = tk.Frame(
        window,
        bg="white"
    )
    cards_frame.pack(pady=10)

    # TOTAL STUDENTS

    total_card = tk.Frame(
        cards_frame,
        bg="#EAF2F8",
        bd=1,
        relief="solid",
        width=180,
        height=100
    )
    total_card.grid(
        row=0,
        column=0,
        padx=8
    )
    total_card.pack_propagate(False)

    tk.Label(
        total_card,
        text="TOTAL STUDENTS",
        font=("Arial", 10, "bold"),
        bg="#EAF2F8"
    ).pack(pady=(15, 5))

    tk.Label(
        total_card,
        text=str(total_students),
        font=("Arial", 22, "bold"),
        fg="#1F4E78",
        bg="#EAF2F8"
    ).pack()

    # PASSED

    passed_card = tk.Frame(
        cards_frame,
        bg="#E8F6EF",
        bd=1,
        relief="solid",
        width=180,
        height=100
    )
    passed_card.grid(
        row=0,
        column=1,
        padx=8
    )
    passed_card.pack_propagate(False)

    tk.Label(
        passed_card,
        text="PASSED STUDENTS",
        font=("Arial", 10, "bold"),
        bg="#E8F6EF"
    ).pack(pady=(15, 5))

    tk.Label(
        passed_card,
        text=str(passed_students),
        font=("Arial", 22, "bold"),
        fg="#1F4E78",
        bg="#E8F6EF"
    ).pack()

    # FAILED

    failed_card = tk.Frame(
        cards_frame,
        bg="#FDEDEC",
        bd=1,
        relief="solid",
        width=180,
        height=100
    )
    failed_card.grid(
        row=0,
        column=2,
        padx=8
    )
    failed_card.pack_propagate(False)

    tk.Label(
        failed_card,
        text="FAILED STUDENTS",
        font=("Arial", 10, "bold"),
        bg="#FDEDEC"
    ).pack(pady=(15, 5))

    tk.Label(
        failed_card,
        text=str(failed_students),
        font=("Arial", 22, "bold"),
        fg="#922B21",
        bg="#FDEDEC"
    ).pack()

    # ---------------- PERFORMANCE ----------------

    performance_title = tk.Label(
        window,
        text="CLASS PERFORMANCE",
        font=("Arial", 15, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    performance_title.pack(pady=(20, 10))

    performance_frame = tk.Frame(
        window,
        bg="#F7F9F9",
        bd=1,
        relief="solid"
    )
    performance_frame.pack(
        padx=100,
        fill="x"
    )

    # Highest

    tk.Label(
        performance_frame,
        text="Highest Percentage",
        font=("Arial", 11, "bold"),
        bg="#F7F9F9"
    ).grid(
        row=0,
        column=0,
        sticky="w",
        padx=30,
        pady=12
    )

    tk.Label(
        performance_frame,
        text=f"{highest_percentage:.2f}%",
        font=("Arial", 11, "bold"),
        fg="#1F4E78",
        bg="#F7F9F9"
    ).grid(
        row=0,
        column=1,
        sticky="e",
        padx=30
    )

    # Lowest

    tk.Label(
        performance_frame,
        text="Lowest Percentage",
        font=("Arial", 11, "bold"),
        bg="#F7F9F9"
    ).grid(
        row=1,
        column=0,
        sticky="w",
        padx=30,
        pady=12
    )

    tk.Label(
        performance_frame,
        text=f"{lowest_percentage:.2f}%",
        font=("Arial", 11, "bold"),
        bg="#F7F9F9"
    ).grid(
        row=1,
        column=1,
        sticky="e",
        padx=30
    )

    # Class Average

    tk.Label(
        performance_frame,
        text="Class Average",
        font=("Arial", 11, "bold"),
        bg="#F7F9F9"
    ).grid(
        row=2,
        column=0,
        sticky="w",
        padx=30,
        pady=12
    )

    tk.Label(
        performance_frame,
        text=f"{class_average:.2f}%",
        font=("Arial", 11, "bold"),
        fg="#1F4E78",
        bg="#F7F9F9"
    ).grid(
        row=2,
        column=1,
        sticky="e",
        padx=30
    )

    performance_frame.columnconfigure(
        1,
        weight=1
    )

    # ---------------- FOOTER ----------------

    tk.Label(
        window,
        text="Class performance summary",
        font=("Arial", 9, "italic"),
        fg="gray",
        bg="white"
    ).pack(pady=20)


def student_ranking():
    students = get_students()

    window = tk.Toplevel()
    window.title("Student Ranking")
    window.geometry("850x600")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="STUDENT RANKING",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="STUDENT PERFORMANCE RANKING",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- TABLE FRAME ----------------

    table_frame = tk.Frame(
        window,
        bg="white"
    )
    table_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=10
    )

    columns = (
        "Rank",
        "Student ID",
        "Name",
        "Percentage"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )

    # ---------------- HEADINGS ----------------

    table.heading(
        "Rank",
        text="RANK"
    )

    table.heading(
        "Student ID",
        text="STUDENT ID"
    )

    table.heading(
        "Name",
        text="NAME"
    )

    table.heading(
        "Percentage",
        text="PERCENTAGE"
    )

    # ---------------- COLUMN WIDTHS ----------------

    table.column(
        "Rank",
        width=100,
        anchor="center"
    )

    table.column(
        "Student ID",
        width=180,
        anchor="center"
    )

    table.column(
        "Name",
        width=250,
        anchor="center"
    )

    table.column(
        "Percentage",
        width=180,
        anchor="center"
    )

    # ---------------- STYLE ----------------

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        font=("Arial", 11),
        rowheight=38,
        background="white",
        foreground="black",
        fieldbackground="white",
        borderwidth=1
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 11, "bold"),
        background="#1F4E78",
        foreground="white",
        padding=10
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#D6EAF8")
        ],
        foreground=[
            ("selected", "black")
        ]
    )

    style.map(
        "Treeview.Heading",
        background=[
            ("active", "#1F4E78")
        ],
        foreground=[
            ("active", "white")
        ]
    )

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    # ---------------- SCROLLBAR ----------------

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    # ---------------- GET RANKING ----------------

    ranking = []

    for student in students:

        if "marks" not in student:
            continue

        result = calculate_result(
            student["marks"]
        )

        ranking.append(
            (
                student["id"],
                student["name"],
                result[1]
            )
        )

    ranking.sort(
        key=lambda x: x[2],
        reverse=True
    )

    # ---------------- INSERT DATA ----------------

    rank = 1

    for student_id, name, percentage in ranking:

        table.insert(
            "",
            "end",
            values=(
                rank,
                student_id,
                name,
                f"{percentage:.2f}%"
            )
        )

        rank += 1

    # ---------------- NO DATA ----------------

    if len(ranking) == 0:

        messagebox.showinfo(
            "Student Ranking",
            "No students with marks found."
        )

def show_unique_data():
    window = tk.Toplevel()
    window.title("Unique City and Course")
    window.geometry("700x550")
    window.configure(bg="white")

    # ---------------- HEADER ----------------

    title = tk.Label(
        window,
        text="UNIQUE CITY AND COURSE",
        font=("Arial", 24, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    subtitle = tk.Label(
        window,
        text="UNIQUE STUDENT INFORMATION",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#1F4E78"
    )
    subtitle.pack(pady=15)

    # ---------------- GET STUDENTS ----------------

    students = get_students()

    if len(students) == 0:
        messagebox.showinfo(
            "Unique Data",
            "No students found."
        )
        return

    cities = set()
    courses = set()

    for student in students:
        cities.add(student["city"])
        courses.add(student["course"])

    # ---------------- MAIN FRAME ----------------

    main_frame = tk.Frame(
        window,
        bg="white"
    )
    main_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=10
    )

    # ---------------- CITY FRAME ----------------

    city_frame = tk.Frame(
        main_frame,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )
    city_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=10
    )

    city_title = tk.Label(
        city_frame,
        text="UNIQUE CITIES",
        font=("Arial", 15, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=10
    )
    city_title.pack(fill="x")

    city_list_frame = tk.Frame(
        city_frame,
        bg="white"
    )
    city_list_frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    city_scrollbar = ttk.Scrollbar(
        city_list_frame,
        orient="vertical"
    )

    city_list = tk.Listbox(
        city_list_frame,
        font=("Arial", 12),
        bg="white",
        fg="black",
        selectbackground="#D6EAF8",
        selectforeground="black",
        borderwidth=0,
        highlightthickness=0,
        yscrollcommand=city_scrollbar.set
    )

    city_scrollbar.config(
        command=city_list.yview
    )

    city_list.pack(
        side="left",
        fill="both",
        expand=True
    )

    city_scrollbar.pack(
        side="right",
        fill="y"
    )

    for city in sorted(cities):
        city_list.insert(
            "end",
            city
        )

    # ---------------- COURSE FRAME ----------------

    course_frame = tk.Frame(
        main_frame,
        bg="white",
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )
    course_frame.pack(
        side="right",
        fill="both",
        expand=True,
        padx=10
    )

    course_title = tk.Label(
        course_frame,
        text="UNIQUE COURSES",
        font=("Arial", 15, "bold"),
        bg="#1F4E78",
        fg="white",
        pady=10
    )
    course_title.pack(fill="x")

    course_list_frame = tk.Frame(
        course_frame,
        bg="white"
    )
    course_list_frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    course_scrollbar = ttk.Scrollbar(
        course_list_frame,
        orient="vertical"
    )

    course_list = tk.Listbox(
        course_list_frame,
        font=("Arial", 12),
        bg="white",
        fg="black",
        selectbackground="#D6EAF8",
        selectforeground="black",
        borderwidth=0,
        highlightthickness=0,
        yscrollcommand=course_scrollbar.set
    )

    course_scrollbar.config(
        command=course_list.yview
    )

    course_list.pack(
        side="left",
        fill="both",
        expand=True
    )

    course_scrollbar.pack(
        side="right",
        fill="y"
    )

    for course in sorted(courses):
        course_list.insert(
            "end",
            course
        )



def run_app():

    root = tk.Tk()

    root.title("Student Management System")
    root.geometry("1000x700")
    root.configure(bg=BG_COLOR)
    root.resizable(False, False)

    # =========================================================
    # HEADER
    # =========================================================

    header = tk.Frame(
        root,
        bg=PRIMARY_COLOR,
        height=150
    )
    header.pack(
        fill="x"
    )

    header.pack_propagate(False)

    title = tk.Label(
        header,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Arial", 26, "bold"),
        bg=PRIMARY_COLOR,
        fg="white"
    )
    title.pack(
        pady=(28, 5)
    )

    subtitle = tk.Label(
        header,
        text="Manage Students, Marks and Results",
        font=("Arial", 12),
        bg=PRIMARY_COLOR,
        fg="white"
    )
    subtitle.pack()

    # =========================================================
    # DASHBOARD TITLE
    # =========================================================

    dashboard_title = tk.Label(
        root,
        text="DASHBOARD",
        font=("Arial", 16, "bold"),
        bg=BG_COLOR,
        fg=PRIMARY_COLOR
    )
    dashboard_title.pack(
        pady=(22, 10)
    )

    # =========================================================
    # MAIN CARD
    # =========================================================

    button_frame = tk.Frame(
        root,
        bg=CARD_COLOR,
        padx=35,
        pady=20,
        highlightbackground="#D6EAF8",
        highlightthickness=1
    )

    button_frame.pack(
        padx=80,
        pady=5
    )

    # =========================================================
    # STUDENT MANAGEMENT SECTION
    # =========================================================

    student_section = tk.Label(
        button_frame,
        text="STUDENT MANAGEMENT",
        font=("Arial", 12, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )

    student_section.grid(
        row=0,
        column=0,
        columnspan=3,
        pady=(5, 12)
    )

    # =========================================================
    # BUTTON STYLE FUNCTION
    # =========================================================

    def create_button(text, command, row, column):

        button = tk.Button(
            button_frame,
            text=text,
            width=18,
            height=2,
            command=command,
            font=("Arial", 10, "bold"),
            bg=BUTTON_COLOR,
            fg="white",
            activebackground=PRIMARY_COLOR,
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        )

        button.grid(
            row=row,
            column=column,
            padx=10,
            pady=7
        )

        return button

    # =========================================================
    # STUDENT MANAGEMENT BUTTONS
    # =========================================================

    create_button(
        "Add Student",
        add_student,
        1,
        0
    )

    create_button(
        "View Students",
        view_students,
        1,
        1
    )

    create_button(
        "Search Student",
        search_student,
        1,
        2
    )

    create_button(
        "Update Student",
        update_student,
        2,
        0
    )

    create_button(
        "Delete Student",
        delete_student,
        2,
        1
    )

    create_button(
        "Unique City & Course",
        show_unique_data,
        2,
        2
    )

    # =========================================================
    # MARKS & RESULTS SECTION
    # =========================================================

    result_section = tk.Label(
        button_frame,
        text="MARKS & RESULTS",
        font=("Arial", 12, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )

    result_section.grid(
        row=3,
        column=0,
        columnspan=3,
        pady=(22, 12)
    )

    # =========================================================
    # MARKS & RESULT BUTTONS
    # =========================================================

    create_button(
        "Enter Marks",
        enter_marks,
        4,
        0
    )

    create_button(
        "Generate Result",
        generate_result,
        4,
        1
    )

    create_button(
        "Class Report",
        class_report,
        4,
        2
    )

    create_button(
        "Student Ranking",
        student_ranking,
        5,
        1
    )

    # =========================================================
    # FOOTER
    # =========================================================

    footer = tk.Label(
        root,
        text="Student Management & Result Analysis System",
        font=("Arial", 9),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )

    footer.pack(
        pady=12
    )

    # =========================================================
    # START APPLICATION
    # =========================================================

    root.mainloop()

if __name__ == "__main__":
    run_app()