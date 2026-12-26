#4. Unique Student Attendance Create two sets representing students attending classes on Monday and Tuesday.
#• Find students who attended both days. • Find students who attended only Monday. • Find students who attended only Tuesday.
def student():
    Monday = {"Arya","Sahil","Riya","Satyam","Prajakta"}
    Tuesday = {"Arya","Sahil","Riya","Ritesh","Prajakta"}
    print("Monday Attendance =", Monday)
    print("Tuesday Attendance =", Tuesday)
    print(f"Attended both days= {Monday.intersection(Tuesday)}")
    print(f"Attended on Monday= {Monday.difference(Tuesday)}")
    print(f"Attended on Tuesday= {Tuesday.difference(Monday)}")
student()



