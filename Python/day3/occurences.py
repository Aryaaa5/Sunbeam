def remove():
    list=[10,20,10,30,10,40,50]
    num = int(input("Enter number to remove: "))
    list1=[]
    for i in list:
        if i != num:
            list1.append(i)
    print("Updated list:", list1)
remove()