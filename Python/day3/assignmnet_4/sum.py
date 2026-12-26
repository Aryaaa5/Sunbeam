#Write a program to find the sum of all elements in a list.
def sum():
    list=[10,20,30,40,50]
    sum=0
    for i in list:
        sum=sum+i
    print("List:",list)
    print("Sum of elements:",sum)
sum()