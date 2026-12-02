Year=int(input("enter the year"))
if(Year%4==0):
if(Year%400==0):
    print("leap year")
else:
    print("not a leap year")
