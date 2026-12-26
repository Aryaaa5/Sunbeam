#5. Create a set of fruits. Add three new fruits and remove two existing fruits. 
def fruits():
    Fruit={"Apple","Mango","Strawberry","Orange"}
    print("Fruits = ",Fruit)
    Fruit.add("Blueberry")
    Fruit.add("Chikko")
    Fruit.add("Pineapple")
    print("After adding new fruits= ",Fruit)
    Fruit.remove("Blueberry")
    Fruit.remove("Orange")
    print("After removing fruits= ",Fruit)
fruits()