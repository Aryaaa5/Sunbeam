class circle:
    def __init__(self,radius):
        self.radius=radius
    
    def area(self):
            return 3.14*self.radius*self.radius
    
    def display(self):
        print("Area of circle= ",self.area())
    
c1=circle(10)
c1.display()

