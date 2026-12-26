#9. Tuple Unpacking - Create a tuple containing a person's name, age, and city. - 
# Unpack the tuple into three variables. - Display each variable
def person():
    data = ("Arya", 21, "Ichalkaranji")
    print("Tuple =", data)
    name, age, city = data
    print("Name:", name)
    print("Age:", age)
    print("City:", city)
person()
