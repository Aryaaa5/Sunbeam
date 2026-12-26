class Battery:
    def __init__(self, capacity):
        self.capacity = capacity
class Mobile:
    def __init__(self, brand, battery):
        self.brand = brand
        self.battery = battery
    def display(self):
        print("Mobile Brand:", self.brand)
        print("Battery Capacity:", self.battery.capacity)
b = Battery("5000 mAh")
m = Mobile("Samsung", b)
m.display()