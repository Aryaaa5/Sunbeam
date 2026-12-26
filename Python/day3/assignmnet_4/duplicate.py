def duplicate():
    list=[10,20,10,30,20,40,50]
    new_list = []
    for i in list:
        if i not in new_list:
            new_list.append(i)
    print("Original list:",list)
    print("List without duplicates:", new_list)
duplicate()