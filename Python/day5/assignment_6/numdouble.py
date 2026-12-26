def double():
    numbers = [5, 10, 15, 20, 25, 30]
    greater = list(filter(lambda x: x > 10, numbers))
    result = list(map(lambda x: x * 2, greater))
    print("Numbers greater than 10:", greater)
    print("Doubled Numbers:", result)

double()