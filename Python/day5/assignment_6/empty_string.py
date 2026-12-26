def remove_empty():
    words = ["Hello", "", "Python", "", "World", ""]
    result = list(filter(lambda x: x != "", words))
    print("List without empty strings:", result)
remove_empty()