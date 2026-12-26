def greater():
    list= [5,10,15,20,25,30]
    list1=[]
    for i in list:
        if i > 10:
            list1.append(i)
    print("Numbers greater than 10:",list1)
greater()