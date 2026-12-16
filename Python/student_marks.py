marks1=float(input("Enter marks of subject 1: "))
marks2=float(input("Enter marks of subject 2: "))
marks3=float(input("Enter marks of subject 3: "))
average=(marks1+marks2+marks3)/3
print("The average Marks = ",average)
if average>=90 and average<=100:
    print("Grade A")
elif average>=80 :
    print("Grade B")
elif average>=70 :      
    print("Grade C")
elif average>=60 :
    print("Grade D")
else:
    print("FAIL")