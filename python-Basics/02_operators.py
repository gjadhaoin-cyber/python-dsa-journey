# Q1: Smart Shopping Calculator

price = 2499
quantity = 3
discount = 15
gst = 18

total = price * quantity
discount_amount = total * discount / 100

total -= discount_amount

gst_amount = total * gst / 100
total += gst_amount

print("Total Price:", 2499 * 3)
print("Discount:", discount_amount)
print("GST:", gst_amount)
print("Final Amount:", total)

# Q2: Number Analysis

num = int(input("Enter a number: "))

print("Even:", num % 2 == 0)
print("Divisible by 3 and 5:", num % 3 == 0 and num % 5 == 0)
print("Between 100 and 500:", num > 100 and num < 500)
print("Three-digit number:", 100 <= num <= 999 or -999 <= num <= -100)
print("Positive:", num > 0)

# Q3: Student Eligibility Checker

age = 21
percentage = 78.5
attendance = 85
course = "MCA"

age_eligible = age >= 18
passed = percentage >= 40
attendance_eligible = attendance >= 75
course_eligible = course in ["MCA", "MBA", "MCS"]

final_eligibility = (
    age_eligible and
    passed and
    attendance_eligible and
    course_eligible
)

print("Age Eligible:", age_eligible)
print("Passed:", passed)
print("Attendance Eligible:", attendance_eligible)
print("Course Eligible:", course_eligible)
print("Final Eligibility:", final_eligibility)

# Q4: Electricity Bill Calculator

units = int(input("Enter electricity units: "))

bill = min(units, 100) * 5

if units > 100:
    bill += min(units - 100, 100) * 7

if units > 200:
    bill += (units - 200) * 10

print("Units Consumed:", units)
print("Total Electricity Bill: Rs.", bill)

# Q5: Salary Increment Calculator

salary = float(input("Enter current salary: "))
experience = int(input("Enter experience in years: "))

if salary < 30000:
    increment = 20
elif salary <= 50000:
    increment = 15
else:
    increment = 10

if experience > 5:
    increment += 5

increment_amount = salary * increment / 100
new_salary = salary + increment_amount

print("Current Salary:", salary)
print("Increment Percentage:", increment, "%")
print("Increment Amount:", increment_amount)
print("New Salary:", new_salary)