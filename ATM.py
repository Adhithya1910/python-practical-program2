balance = int(input("Enter balance: "))
amount = int(input("Enter withdrawal amount: "))
if amount > 0:
    if amount % 100 == 0:
        if amount <= balance - 1000:
            balance = balance - amount
            print("Withdrawal successful")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance or minimum balance not maintained")
    else:
        print("Enter amount in multiples of 100")
else:
    print("Invalid amount")
  
