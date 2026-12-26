num=input("Enter a 4-digit number: ")
num=int(num)            
a=num//1000
b=(num//100)%10
c=(num//10)%10
d=num%10
print(f"The thousands digit is: {a}")
print(f"The hundreds digit is: {b}")
print(f"The tens digit is: {c}")
print(f"The units digit is: {d}")   
