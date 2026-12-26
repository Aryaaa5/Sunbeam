def positive():
    numbers = [-10, 20, -30, 40, 50, -5]
    result = list(filter(lambda x: x > 0, numbers))
    print("Positive Numbers:", result)
positive()