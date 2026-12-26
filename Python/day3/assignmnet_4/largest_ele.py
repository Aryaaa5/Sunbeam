#. Write a program to find the largest element in a list without using max()
def largest():
    list=[10,25,5,40,15]
    largest=list[0]
    for i in list:
        if i>largest:
            largest=i
    print("Largest element is:",list)
largest()