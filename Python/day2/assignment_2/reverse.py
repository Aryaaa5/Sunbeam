def reverse():
    num=int(input("Enter the number n: "))
    print(f"The number n= {num}")
    rev=0
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num=num//10
    print(f"The reverse of the number n is {rev}")
reverse()