def even():
    list=[5,10,15,20,25,30]
    new_list=[]
    for i in list:
        if i%2==0:
            new_list.append(i)
    print("Even numbers:", new_list)
even()