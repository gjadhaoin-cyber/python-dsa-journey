#1 Division by zero
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("cannot divide by zero")

#2 Invaild input
try:
    age=int(input("Enter your age:"))
    print("your age is:",age)
except ValueError:
    print("Please enter a valid number")

#3 Multiple exceptions
try:
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))

    print(a/b)

except ValueError:
    print("only numbers are allowed!")
except ZeroDivisionError:
    print("Cannot divide by zero!")

#4 Finally block
try:
    file=open("demo.txt","r")
    print(file.read())
except FileNotFoundError:
    print("File not found!")
finally:
    print("Program Execution completed!")

#5 Raise Execption
try:
    age=int(input("Enter your age:"))
    if age<18:
        raise ValueError("Age must be 18 or older!")
    print("Your age is:",age)
    print("Access granted!")

except ValueError as e:
    print("Error:",e)


