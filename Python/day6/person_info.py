class Person:
    def __init__(self,Name:str,Age:int):
        self.name = Name
        self.age = Age
    def print_details(self):
        print(f"Name :{self.name}")
        print(f"Age : {self.age}")
p1 = Person("Arya",21)
p2 = Person("Sahil",20)
p1.print_details()
p2.print_details()
print(f"p1 = {p1.__dict__}")
print(f"p2 = {p2.__dict__}")




