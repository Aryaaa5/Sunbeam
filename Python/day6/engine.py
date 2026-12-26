class Engine:
    def __init__(self, power):
        self.power = power
class Car:
    def __init__(self, name, engine):
        self.name = name
        self.engine = engine

    def display(self):
        print("Car Name:", self.name)
        print("Engine Power:", self.engine.power)
e = Engine("1500 CC")
c = Car("BMW", e)
c.display()