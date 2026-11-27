#Q1. Student Information System
#Store the following information using appropriate data types:
#- Student name,Roll number,Age, Percentage,Is enrolled (True/False),Subjects (list)
#Print each value along with its data type.
name="Sayali"
roll_number=101
age=21
percentage=98.67
is_enrolled=True
subjects=["Python","Java","DBMS","Advance DBMS"]

print("Student Name:",name,type(name))
print("Roll_number:",roll_number,type (roll_number))
print("Age:",age,type(age))
print("Percentage:",percentage, type(percentage))
print("Enrolled:", is_enrolled, type(is_enrolled))
print("Subjects:",subjects, type(subjects))

#Q2. Type Conversion Challenge
#Given:a = "150"
#b = "25.5"
#c = "100"
#Convert a into an integer.
#Convert b into a float.
#Convert c into an integer.
#Calculate their sum and average.
a="150"
b="25.5"
c="100"

a=int(a)
b=float(b)
c=int(c)

sum=a+b+c
average=sum/3
print("Sum:",sum)
print("Average:",average)

#Q3. Variable swapping
#swap the values of three variables without creating another variable.
a=10
b=20
c=30
a,b,c=c,a,b
print("After swapping:")
print("a=",a)
print("b=",b)
print("c=",c)

#Q4. Shopping Bill
#Store:
# Product name,Product price,Quantity,Discount percentage,GST percentage
#Calculate the final bill and display all details.

product_name = "Laptop"
price = 50000
quantity = 2
discount = 10
gst = 18

total = price * quantity
discount_amount = total * discount / 100
discounted_price = total - discount_amount

gst_amount = discounted_price * gst / 100
final_bill = discounted_price + gst_amount

print("Product:", product_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)
print("Discount:", discount_amount)
print("GST:", gst_amount)
print("Final Bill:", final_bill)


# Q5: Data Type Investigation

a = 10
b = 10.0
c = "10"
d = True
e = 10 + 5.5
f = "Python" * 3

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))

# Q6: Employee Profile

employee_name = "Rahul"
employee_id = 1001
age = 25
salary = 45000.50
department = "Software Development"
experience = 2.5
is_permanent = True
skills = ["Python", "Java", "SQL"]

print("========== EMPLOYEE PROFILE ==========")
print("Name:", employee_name)
print("Employee ID:", employee_id)
print("Age:", age)
print("Salary:", salary)
print("Department:", department)
print("Experience:", experience, "years")
print("Permanent Employee:", is_permanent)
print("Skills:", skills)
print("======================================")




