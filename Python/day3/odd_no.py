#Write a program to count how many odd numbers are present in a list.
def odd():
    list=[5, 10, 15, 20, 25, 30, 35, 40]
    count=0
    for i in list:
        if i%2!=0:
         count += 1
    print("List:",list)
    print("Total odd numbers:", count)

odd()