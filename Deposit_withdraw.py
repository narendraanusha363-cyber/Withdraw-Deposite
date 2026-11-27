name = input("Enter Customer name:")
balance = float(input("Enter initial balance:"))

deposit = float(input("Enter deposite amount:"))
balance = balance + deposit

withdraw = float(input("Enter withdrawl amount:"))

if balance - withdraw >= 2000:
    balance = balance - withdraw 
    print("Withdrawal successful")
else:
    print("Minimum balance should be 2000")

print("Customer name:", name)
print("Updated balance:", balance)