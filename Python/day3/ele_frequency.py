def frequency():
    list=[10,20,10,30,10,40,20]
    num=int(input("Enter number: "))
    count=0
    for i in list:
        if i==num:
           count += 1
    print("Frequency:", count)
frequency()