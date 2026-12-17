calls=int(input("Enter the number of calls made: "))
if calls<=0:
    print("Invalid input number of calls.")
elif calls<=100:
    bill=200
    print(f"The total bill is: {bill}")
elif calls<=150:
    bill=200+(calls-100)*0.60
    print(f"The total bill is: {bill}")
elif calls<=200:
    bill=200+(calls-100)*0.60+(calls-150)*0.50
    print(f"The total bill is: {bill}")
else:
    bill=200+(calls-100)*0.60+(calls-150)*0.50+(calls-200)*0.40
    print(f"The total bill is: {bill}")
if calls>=0:
    print("Monthly telephone bill is: ",bill)