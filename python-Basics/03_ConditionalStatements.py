# Student Grading System

percentage = float(input("Enter your percentage: "))

if percentage >= 75:
    print("Distinction")
elif percentage >= 60:
    print("First Class")
elif percentage >= 50:
    print("Second Class")
elif percentage >= 40:
    print("Pass")
else:
    print("Fail")



# ATM Management System

balance = 10000

print("1. Check Balance")
print("2. Withdraw Money")
print("3. Deposit Money")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Available Balance:", balance)

elif choice == 2:
    amount = float(input("Enter withdrawal amount: "))

    if amount > 0 and amount <= balance:
        balance -= amount
        print("Withdrawal Successful!")
        print("Remaining Balance:", balance)
    else:
        print("Invalid amount or insufficient balance!")

elif choice == 3:
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Deposit Successful!")
        print("Updated Balance:", balance)
    else:
        print("Invalid deposit amount!")

else:
    print("Invalid choice!")



# Leap Year Checker

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# Login System

username = "gauri"
password = "python123"
account_active = True

user = input("Enter username: ")
pwd = input("Enter password: ")

if user == username and pwd == password:

    if account_active:
        print("Login Successful!")
    else:
        print("Your account is inactive!")

else:
    print("Invalid username or password!")


