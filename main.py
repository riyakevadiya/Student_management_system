from student import add_students, view_students, search_student, update_student, delete_student, students
from file_manager import save_students, load_students
from result import add_marks,generate_result
from reports import student_result_report,class_result_analysis,student_ranking,show_unique_data
from database import get_students

def menu():
    print('Welcome to the student management system')
    print('1. Add Student')
    print('2. View Students')
    print('3. Search Student')
    print('4. Update Student')
    print('5. Delete Student')
    print('6. Enter Marks')
    print('7. Generate Result')
    print('8. Generate Class Report')
    print('9. Class Result Analysis')
    print('10. Student Ranking')
    print('11. Unique city and course')
    print('12. Save Data')
    print('13. Load Data')
    print('0. Exit')

students.extend(load_students())


def main():
    while True:
         menu()

         choice = input('Enter your choice: ')
         
         if choice == '1':
                 add_students()
         
         elif choice == '2':
                 view_students()
         
         elif choice == '3':
                 search_student()
                 
         elif choice == '4':
                 update_student()
         
         elif choice == '5':
                 delete_student()
         
         elif choice == '6':
                  add_marks(students)
                  save_students(students)
         
         elif choice == '7':
                  generate_result(students)
         
         elif choice == '8':
                  student_result_report(students)
         
         elif choice == '9':
                  class_result_analysis(students)
         
         elif choice == '10':
                  student_ranking(students)
         
         elif choice == '11':
                  show_unique_data(students)
         
         elif choice == '12':
                     save_students(students)
         
         elif choice == '13':
                     students.clear()
                     students.extend(get_students())
         
         elif choice == '0':
                 print('Exiting the program...')
                 break
         else:
                 print('Invalid choice. Please try again.')

if __name__ == '__main__':
        main()