#Use map()to create a new list containing the square of each number from a given list
def square():
    numbers = [1, 2, 3, 4, 5]
    print("Original List:", numbers)
    result = list(map(lambda x: x * x, numbers))
    print("Square of Each Number:", result)
square()