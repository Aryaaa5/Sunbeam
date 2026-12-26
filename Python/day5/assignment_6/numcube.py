def cube():
    numbers = [1, 2, 3, 4, 5]
    result = list(map(lambda x: x ** 3, numbers))
    print("Original List:", numbers)
    print("Cube:", result)
cube()