def merge():
    list1=[10, 20, 30]
    list2=[40, 50, 60]
    new_list = []
    for i in list1:
        new_list.append(i)
    for i in list2:
        new_list.append(i)
    print("Merged list:", new_list)
merge()