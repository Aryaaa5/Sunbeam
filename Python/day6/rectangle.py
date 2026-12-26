class rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def display(self):
        print("length = ",self.length)
        print("breadth = ",self.breadth)
        print("Area of rectangle= ",self.area())
    def area(self):
        return self.length*self.breadth

a1=rectangle(10,20)
a1.display()


