# Product Inventory Management System
def product():
    products = {
        "Laptop": 10,
        "Mobile": 15,
        "Keyboard": 5,
        "Mouse": 0,
        "Headphones": 8
    }
    print("Available Products:")
    for name, quantity in products.items():
        print(name, ":", quantity)
    name = input("Enter product name: ")
         
    quantity = int(input("Enter quantity to purchase: "))
    if quantity > 0 and quantity <= products[name]:
                products[name] -= quantity
                print("Purchase successful!")
                print("Remaining quantity:", products[name])
    else:
                print("Insufficient stock or invalid quantity.")          
    print("Out of Stock Products:")
    found = False
    for name, quantity in products.items():
        if quantity == 0:
            print(name)
            found = True
    if not found:
        print("No products are out of stock.")
product()
