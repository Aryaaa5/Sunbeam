# Write a program to find the smallest element in a list without using min()
def smallest():
    list=[10,25,5,40,15]
    smallest=list[0]
    for i in list:
        if i< smallest:
            smallest=list
    print("smallest element is:",smallest)


smallest()