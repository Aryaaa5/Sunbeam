#Use map()to convert a list of integers into a list of strings
def integers():
    numbers = [10, 20, 30, 40, 50]
    print("Original List:", numbers)
    result = list(map(str, numbers))
    print("List of Strings:", result)
integers()