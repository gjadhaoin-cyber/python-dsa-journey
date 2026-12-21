
# Creating a user-defined exception
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or older!")

    print("Your age is:", age)
    print("Access granted!")

except InvalidAgeError as e:
    print("Custom Error:", e)

except ValueError:
    print("Please enter a valid number!")

finally:
    print("Program execution completed!")
