def age():
   age=int(input("Enter person's age: "))
   print(f"person's age : {age}")
   if age >= 18:
       print("person is eligible to vote.")
   else:
       print("person is not eligible to vote.")
age()