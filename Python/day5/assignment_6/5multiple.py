def multiple():
    numbers = [10, 12, 15, 22, 25, 30, 33, 40]
    result = list(filter(lambda x: x % 5 == 0, numbers))
    print("Multiples of 5:", result)
multiple()