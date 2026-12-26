class student():
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print("Student Name: ",self.name)
        print("Student Marks: ",self.marks)

s1=student("Arya",95)
s1.display()