class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        f = (self.celsius * 9/5) + 32
        print("Fahrenheit:", f)
t = Temperature(25)
t.to_fahrenheit()