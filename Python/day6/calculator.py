class calculator():
    def __init__(self,a:int,b:int):
        self.a=a
        self.b=b
    def add(self):
        return self.a+self.b
    def subtract(self):
        return self.a - self.b
    def multiply(self):
         return self.a*self.b
    def divide(self):
        return self.a/self.b
    def display(self):
        print("Addition = ",self.add())
        print("Subtraction = ",self.subtract())
        print("Multiplication = ",self.multiply())
        print("Division= ",self.divide())

c1=calculator(5,10)
c1.display()










                        




                        