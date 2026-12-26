#Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
# Formula: F = (C × 9/5) + 3
def convert():
    celsius = [0, 10, 20, 30, 40]
    fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
    print("Celsius:", celsius)
    print("Fahrenheit:", fahrenheit)

convert()