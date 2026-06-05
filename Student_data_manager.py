class Student:
    def __init__(self, roll_no, name, branch):
        self.roll_no = roll_no
        self.name = name
        self.branch = branch

    def __str__(self):
        return f"Roll No: {self.roll_no}, Name: {self.name}, branch: {self.branch}"


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")

        self.students.append(Student(roll_no, name, branch))
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No records found.")
            return

        for student in self.students:
            print(student)

    def search_student(self):
        roll_no = input("Enter Roll No to Search: ")

        for student in self.students:
            if student.roll_no == roll_no:
                print(student)
                return

        print("Student Not Found!")

    def update_student(self):
        roll_no = input("Enter Roll No to Update: ")

        for student in self.students:
            if student.roll_no == roll_no:
                student.name = input("Enter New Name: ")
                student.branch = input("Enter New Branch: ")
                print("Record Updated Successfully!")
                return

        print("Student Not Found!")

    def delete_student(self):
        roll_no = input("Enter Roll No to Delete: ")

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Record Deleted Successfully!")
                return

        print("Student Not Found!")


manager = StudentManager()

while True:
    print("\n----- STUDENT MANAGEMENT SYSTEM -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        manager.add_student()
    elif choice == "2":
        manager.view_students()
    elif choice == "3":
        manager.search_student()
    elif choice == "4":
        manager.update_student()
    elif choice == "5":
        manager.delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")