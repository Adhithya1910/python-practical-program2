age = int(input("Enter your age: "))
salary = int(input("Enter your monthly salary: "))

if age >= 18:
    if salary >= 20000:
        print("Eligible for loan")
    else:
        print("Not eligible: Salary is too low")
else:
    print("Not eligible: Age must be 18 or above")
