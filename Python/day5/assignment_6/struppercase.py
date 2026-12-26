def uppercase():
    names = ["arya", "Sahil", "priya", "amit"]
    result = list(map(str.upper, names))
    print("Original:", names)
    print("Uppercase:", result)
uppercase()