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



