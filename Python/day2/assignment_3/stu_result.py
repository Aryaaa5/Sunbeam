#Write a function student_result(name, marks) that accepts student name and marks and 
#prints whether the student has passed. Consider marks ≥ 40 as passing. 
def student_result(name,marks):
    if marks >=40:
        print(name,"has passed the exam with marks",marks)
    else:
        print(name,"has failed the exam with marks",marks)

student_result("Arya",90)
student_result("Sahil",95)
student_result("Ananya",35)
student_result("Rohan",60)
