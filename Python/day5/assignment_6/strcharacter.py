def uppercase():
    words = ["Ram", "Arya", "Python", "Code", "Hi"]
    result = list(map(lambda x: x.upper(),
                    filter(lambda x: len(x) > 3, words)))
    print("Result:", result)
uppercase()