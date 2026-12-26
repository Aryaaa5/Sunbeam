def add():
    numbers = [10, 20, 30, 40, 50]
    result = list(map(lambda x: x + 5, numbers))
    print("Original List:", numbers)
    print("After adding 5:", result)

add()