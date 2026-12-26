def length():
    names = ["Arya","Sahil","Ritesh","Riya","Prajakta"]
    result = list(filter(lambda x: len(x) > 4, names))
    print("Strings:", result)

length()