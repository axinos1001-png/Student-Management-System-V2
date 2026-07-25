import json
from student import Student


class StudentManagement:

    def __init__(self):
        self.students = []
        self.load_data()

    def add_student(self, student):
        self.students.append(student)
        self.save_data()
        print("Student added successfully")

    def view_students(self):
        if not self.students:
            print("No students found.")

        else:
            for student in self.students:
                student.display()    

    def search_student(self):
        found = False
        ask_roll = int(input("Enter the roll number of the student: ")) 
        for student in self.students: 
            if ask_roll == student.roll:
                found = True
                student.display()
                break

        if not found:
                print("No student found.")    

    def update_student(self):
        ask_roll = int(input("Enter the roll number of the student: ")) 
        for student in self.students: 
            if ask_roll == student.roll:
                student.name = input("Enter new name of the student: ")
                student.age = int(input("Enter new age of the student: "))
                student.branch = input("Enter new branch of the student: ")
                student.marks = int(input("Enter new marks of the studnet: "))
                self.save_data()
                print("Student updated successfully!")
                return

        print("No student found.")    

    def delete_student(self):
        ask_roll = int(input("Enter the roll number of the student: ")) 
        for student in self.students: 
            if ask_roll == student.roll:
                self.students.remove(student)
                self.save_data()
                print("Student removed successfully")
                return

        print("No student found.")    

    def average_marks(self):
        if not self.students:
            print("No students found.")
            return

        total = 0
        for student in self.students:
            total += student.marks
            

        average = total / len(self.students)
        print("The average marks of students is :", average )

    def highest_marks(self):
        if not self.students:
            print("No students found.")
            return

        highest = self.students[0]
        for student in self.students:
           if student.marks > highest.marks:
               highest = student

        print("Top Scorer :")
        highest.display()     

    def lowest_marks(self):
        if not self.students:
            print("No students found.")
            return
    
        lowest = self.students[0]
        for student in self.students:
            if student.marks < lowest.marks:
                lowest = student
    
        print("Lowest Scorer :")
        lowest.display()    

    def total_students(self):
        print("Total Students: ", len(self.students))

    def menu(self):
        print("===== Student Management System =====") 
        print("1. Add Student") 
        print("2. View Students")   
        print("3. Search Student")
        print("4. Update Student")   
        print("5. Delete Student")   
        print("6. Average Marks")  
        print("7. Highest Marks")
        print("8. Lowest Marks")
        print("9. Total Students")
        print("10. Exit")

    def save_data(self):
        data = []

        for student in self.students:
            data.append(student.to_dict())

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)   

    def load_data(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            return

        for student_data in data:
            student = Student(
                name=student_data.get("name"),
                age=int(student_data.get("age", 0)),
                roll=int(student_data.get("roll", 0)),
                branch=student_data.get("branch"),
                marks=int(student_data.get("marks", 0)),
            )

            self.students.append(student)
        


            