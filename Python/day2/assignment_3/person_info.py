 #Write a function show_details() that accepts name, age, and city as arguments. 
def show_details(name,age,city):
    print("Name:",name)
    print("Age:",age)
    print("City:",city)
    if age < 18:
        print("Minor")
    elif age >=18 and age <=59:
        print("Adult")
    else:
        print("Senior Citizen")


show_details("John",22,"Sangli")
show_details("Joy",20,"Pune")
show_details("Ayan",15,"Mumbai")
show_details("Ramesh",65,"Nagpur")

