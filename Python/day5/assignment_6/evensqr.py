def even_square():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even = list(filter(lambda x: x % 2 == 0, numbers))
    square = list(map(lambda x: x ** 2, even))
    print("Even Numbers:", even)
    print("Squares:", square)
even_square()