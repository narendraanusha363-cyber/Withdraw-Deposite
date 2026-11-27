name = input("Enter Customer name:")
balance = float(input("Enter initial balance:"))

deposit = float(input("Enter deposite amount:"))
balance = balance + deposit

withdraw = float(input("Enter withdrawl amount:"))
balance = balance - withdraw

print("Customer name:", name)
print("Updated balance:", balance)