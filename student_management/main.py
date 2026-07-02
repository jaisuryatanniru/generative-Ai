''' student management'''

''' 1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Save Data
7. Exit

Enter your choice:'''


import json
import os
students = []

if os.path.exists("students.json"):
    with open("students.json","r")as file:
        students=json.load(file)

# 1
def add_student(rollno, name, cls):
   for student in students:
        if student["rollno"] == rollno:
            print("Roll Number already exists!")
            return
        
   new_student = {
        "rollno": rollno,
        "name": name,
        "cls": cls
    }

   try:
        students.append(new_student)
        save_data()
        print("Student added successfully")

   except:
        print("Please, there is an error")
        print("Try again")


# 2
def view_students():
   if len(students) == 0:
        print("No students found.")
        return
   for i in range(len(students)):
        print(
            str(students[i]["rollno"]) + " "
            + students[i]["name"] + " "
            + str(students[i]["cls"])
        )


# 3
def update_students(rollno, newname, newcls):

   for student in students:
    if(student["rollno"]==rollno):
        student["name"] = newname
        student["cls"] = newcls
   save_data()


# 4
def delete_student(rollno):

    for student in students:
        if(student["rollno"]==rollno):
            students.remove(student)
            save_data()
 
def save_data():
   with open("students.json", "w") as file:
       json.dump(students, file, indent=4)

   print("Data Saved Successfully")

# 5
def exit_():
    exit()


def main():

   print("welcome to student management system:")
   options=['AddStudent','ViewStudents','UpdateStudent','DeleteStudent','SaveData','Exit']

   for i in range(len(options)):
      print(str(i+1)+"."+options[i])
      print()
   option = int(input("Enter option: "))

   if option == 1:

        rollno = int(input("Please enter roll no: "))
        name = input("Please enter name: ")
        cls = int(input("Please enter cls: "))

        add_student(rollno, name, cls)

   elif option == 2:

        view_students()

   elif option == 3:

        rollno = int(input("Please enter the student roll no to be updated: "))
        newname = input("Enter name: ")
        newcls = input("Enter cls: ")

        update_students(rollno, newname, newcls)

   elif option == 4:

        rollno = int(input("Please enter student roll no to be deleted: "))

        delete_student(rollno)
   
   elif (option==5):
       save_data()

   else:

        exit_()


main()