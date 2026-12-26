def number():
    list=[10,-5,20,-15,0,25,-10]
    positive=0
    negative=0
    for i in list:
        if i>0:
            positive += 1
        elif i<0:
            negative += 1
    print("Positive numbers:",positive)
    print("Negative numbers:",negative)
number()