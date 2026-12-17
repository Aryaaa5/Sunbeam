def count():
    num=int(input("Enter the number n: "))
    print(f"The number n= {num}")
    count=0
    while num>0:
        num=num//10
        count=count+1
    print(f"The number of digits in the number n is {count}")
count()

    