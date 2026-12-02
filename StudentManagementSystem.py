import json

class Student():
    def __init__(self , name , rollno , dept , marks):
        self.name = name
        self.rollno = rollno
        self.dept = dept
        self.marks = marks

    def display_detail(self):
        print("Student Name : " , self.name)
        print("Student Roll Number : " , self.rollno)
        print("Student Department : " , self.dept)
        print("Student Marks : " , self.marks)

Students = []

def save_students():
    data = []

    for i in Students:
        data.append({
            "name": i.name,
            "rollno": i.rollno,
            "dept": i.dept,
            "marks": i.marks
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

def load_student():
    try:
        with open("students.json" , "r") as file :
            data = json.load(file)

            for i in data:
                std = Student(
                    i["name"],
                    i["rollno"],
                    i["dept"],
                    i["marks"]
                )

                Students.append(std)

    except FileNotFoundError:
        pass
        

def add_student():
    try:
        name = input("Enter Student name: ")
        rollno = int(input("Enter Roll number : "))

        for i in Students:
            if i.rollno == rollno:
                print("Roll Number already exists!")
                return

        dept = input("Enter Department: ")
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                return

        s1 = Student(name , rollno , dept , marks)
        Students.append(s1)
        save_students()

        print("Student Added Successfully!")

    except ValueError:
            print("Please enter valid numeric values.")   
    

def view_student():
    if not Students:
        print("No Students Record Found!")
        return
    for i in Students:
        i.display_detail()
        print("---------------------------------")

def search_student():
    try:
        search_rollno = int(input("Enter Student Roll Number : "))
        for i in Students:
            if i.rollno == search_rollno:
                i.display_detail()

                break
        else:
            print("Student not found")

    except ValueError:
        print("Please Enter a valid Roll number")


def delete_student():
    try:
        delete_student = int(input("Enter Student Roll Number for delete student record : "))
        for i in Students:
            if i.rollno == delete_student:
                Students.remove(i)
                save_students()
                print("Student removed successfully")
                break
        else :
            print("Student not found : ")

    except ValueError:
        print("Please Enter a valid Roll number")

def update_student():
    try:
        update_student = float(input("Enter student roll Number For updation : "))

        for i in Students:
            if i.rollno == update_student:

                new_name = input("Enter Student new name: ")
                new_dept = input("Enter Student new Department: ")
                new_marks = int(input("Enter Student new marks: "))

                i.name = new_name
                i.dept = new_dept
                i.marks = new_marks

                


                save_students()

                print("Student Details Updated Successfully!")
                i.display_detail()
                break
        else:
            print("Student Not Found")

    except ValueError:
            print("Please Enter a valid Values")


def calculate_grade():
    try :
        calc_grade = int(input("Enter student roll Number: "))

        for i in Students:
            if i.rollno == calc_grade:

                marks = i.marks

                if marks >= 90 :
                    grade = "A+"

                elif marks >= 80:
                    grade = "B+"

                elif marks >= 70:
                    grade = "C+"

                elif marks >= 60:
                    grade = "D+"

                elif marks >= 50:
                    grade = "E+"

                else:
                    grade = "F"

                print("Student Name:", i.name)
                print("Student Marks:", marks)
                print("Student Grade:", grade)
                break

                
        else:
            print("Student Not Found")

    except ValueError:
            print("Please enter a valid Roll Number.")

load_student()

while True:
    print("\nStudent Management System :")
    print("1.Add Student")
    print("2.View All Student")
    print("3.Search Student")
    print("4.Delete Student")
    print("5.Update Student")
    print("6.Calculate Grade")
    print("7.Exit") 

    try :
        user = int(input("Enter Your Choice : "))

        if user ==1 :
            print("Add Student")
            add_student()

        elif user == 2:
            print("View All Student")
            view_student()

        elif user == 3:
            print("Search All Student")
            search_student()

        elif user == 4:
            print("Delete Student Record")
            delete_student()

        elif user == 5:
            print("Update Student")
            update_student()

        elif user == 6:
            print("Calculate Grade")
            calculate_grade()

        elif user == 7:
            print("Program Exit")
            break

        else:
            print("Invalid Choice put number From 1 to 7 to perform such operatins")

    except ValueError:
            print("Please enter a valid number : ")









            

        


