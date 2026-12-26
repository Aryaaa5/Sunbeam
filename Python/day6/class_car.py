class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)
c1 = Car("Toyota", "Fortuner")
c2 = Car("Toyota", "Hyryder" )
c1.display()
c2.display()