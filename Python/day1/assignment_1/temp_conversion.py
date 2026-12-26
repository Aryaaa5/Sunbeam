print("1.Celcius to Farhenheit")
print("2.Farhenheit to Celcius")
choice=int(input("Enter your choice:"))
if choice==1:
    celcius=float(input("Enter temperature in Celcius: "))
    farhenheit=(celcius*9/5)+32
    print(f"{celcius} degree Celcius is equal to {farhenheit} degree Farhenheit")
elif choice==2:
    farhenheit=float(input("Enter temperature in Farhenheit: "))
    celcius=(farhenheit-32)*5/9
    print(f"{farhenheit} degree Farhenheit is equal to {celcius} degree Celcius")
else:
    print("Invalid choice") 