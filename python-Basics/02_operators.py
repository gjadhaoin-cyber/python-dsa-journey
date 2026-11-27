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
