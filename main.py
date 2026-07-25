from student import Student
from manager import StudentManagement

manager = StudentManagement()

while True:
    manager.menu()

    choice = input("Enter your choice: ")
    
    if choice == "1":
        name = input("Enter the name of the student: ")
        try:
            roll = int(input("Enter the roll number of te student: "))     
            age = int(input("Enter the age of the student: "))
            branch = input("Enter the branch of the student: ")
            marks = int(input("Enter the marks of the student: ")) 
           
            student = Student(name, roll, age, branch, marks)   
            manager.add_student(student)

        except ValueError:
            print("Invalid input! Roll, age, and marks must be numbers.")
            
    elif choice == "2":
        manager.view_students()
    elif choice == "3":
        manager.search_student()
    elif choice == "4":
        manager.update_student()
    elif choice == "5":
        manager.delete_student()
    elif choice == "6":
        manager.average_marks()
    elif choice == "7":
        manager.highest_marks()    
    elif choice == "8":
        manager.lowest_marks()
    elif choice == "9":
        manager.total_students()        
    elif choice == "10":
        print("Thank you for using the Student Management System!")    
        break    
    else:
            print("Invalid Choice")