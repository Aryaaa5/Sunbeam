def palindrome():
    num=int(input("Enter the number n:"))
    print(f"The number n={num}")
    rev=0
    temp=num
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp=temp//10
        if num==rev:
            print(f"The number n={num} is a palindrome")
palindrome()