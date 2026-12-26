#Use map() to multiply each element of a list by 10.
def multiply():
    numbers = [1, 2, 3, 4, 5]
    print("Original List:",numbers)
    result = list(map(lambda x:x*10,numbers))
    print("Multiplied List:",result)
multiply()