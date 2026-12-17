#Employee Salary Calculator Write a function calculate_salary() without any parameters. 
#Inside the function: Store basic salary, HRA, and DA in variables. 
#Calculate: HRA = 20% of basic salary DA = 10% of basic salary 
#Gross Salary = Basic + HRA + DA If gross salary is greater than ₹50,000, calculate a bonus of 5%. 
#Otherwise, bonus is( 2%. Print the basic salary, gross salary, bonus, and final salary.
def calculate_salary():
    basic_salary=float(input("Enter the basic salary:"))
    print("Basic Salary:",basic_salary)
    hra=basic_salary*0.2
    print("HRA: ",hra)
    da=basic_salary*0.1
    print("DA: ",da)
    gross_salary=basic_salary+hra+da
    print("Gross Salary:",gross_salary)
    if gross_salary>50000:
        bonus=gross_salary*0.05
    else:
        bonus=gross_salary*0.02
    print("Bonus:",bonus)
    final_salary=gross_salary+bonus
    print("Final Salary: ",final_salary)
calculate_salary()
