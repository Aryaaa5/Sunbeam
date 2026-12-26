#3. Student Marks Management System • Store student names and their marks in a dictionary. 
#• Add new students. • Search for a student. • Update marks. 
#• Delete a student. • Display the topper. 
# Student Marks Management System
def student():
    students = {
        "Arya": 90,
        "Ritesh": 85,
        "Sahil": 95,
        "Riya": 78
    }
    name = input("Enter student name: ")
    if name not in students:
        marks = int(input("Enter marks: "))
        students[name] = marks
        print("Student added successfully!")
    else:
        print("Student already exists.")
    name = input("Enter student name to search: ")
    if name in students:
        print("Student Name:", name)
        print("Marks:", students[name])
    else:
        print("Student not found.")
    name = input("Enter student name: ")
    if name in students:
        marks = int(input("Enter updated marks: "))
        students[name] = marks
        print("Marks updated successfully!")
    else:
        print("Student not found.")
    name = input("Enter student name to delete: ")
    if name in students:
        del students[name]
        print("Student deleted successfully!")
    else:
        print("Student not found.")
        print("\nStudent Records:")
    for name, marks in students.items():
        print(name, ":", marks)
    if students:
        topper = max(students, key=students.get)
        print("Topper:", topper)
        print("Marks:", students[topper])
    else:
        print("No student records available.")       
student()