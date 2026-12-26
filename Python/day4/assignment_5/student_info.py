# Student Information  Create a dictionary containing
#  a student's name, age, roll number, and marks. 
#Display all the details.  Update the student's marks.
#  • Add a new key called grade. 
def student_info():
    student={
        "Name " : "Sahil",
        "Age " : 21,
        "PRN " : "24UET105",
        "Marks " : 95
    }
    print(f"Student :{student}")
    print(f"keys : {student.keys()}")
    print(f"values : {student.values()}")
    print("student collection using a FOR loop :")
    for key in student:
        print(f"{key} : {student[key]}")
    print(f"student = {student}")
    student['Marks '] = 98
    print(f"After updating Marks = {student}")
    print("student collection using a FOR loop :")
    for key in student:
        print(f"{key} : {student[key]}")
    student['Grade '] = "A+"
    print(f"Student after adding Grades= {student}")
    print("student collection using a FOR loop :")
    for key in student:
        print(f"{key} : {student[key]}")
        


student_info()