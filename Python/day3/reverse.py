def reverse():
    list=[10,20,30,40,50]
    list1=[]
    for i in list:
        list1.insert(0, i)
    print("Original list:",list)
    print("Reversed list:",list1)
reverse()