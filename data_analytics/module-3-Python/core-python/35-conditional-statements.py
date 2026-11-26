# conditional statements id check True and False 
# conditional statements are some types 

# types of conditional statements 
# if statements
# if else statements 
# elif statements 
# nested if statements 
# switch statements (python not supported switch)

# if statements ? 
# if is executed when condition is true 
# syntax 
# if condition:
    # statements
    
# examples : 

# true
# age=18
# if age>=18:
#     print('i am adult')

# true
# a=20
# b=10
# if a>b:
#     print("a is greater than b")

# w.a.p to check a greater number take input from users 
# a=int(input("Enter a values :"))
# b=int(input("Enter b values :"))
# if a>b:
#     print("a is greater than b")


# if else : 
# if is executed when condition is true if conditions is false else is executed.
# syntax 
# if condition:
#     statements
# else:
#     condition

# a=20
# b=30
# if a>b:
#     print("a is greater than b")
# else:
#     print("b is greater than a")

# w.a.p to check a number is odd or even 
# even number divisible by 2 and reminder is zero i.e even
# odd : number does not return reminder zero i.e odd

# number=int(input("Enter a Numbers :"))
# if number%2==0:
#     print("Number is even")
# else:
#     print("Number is odd")


# w.a.p to check a year is leap year or not 

# year=int(input("Enter a Year to check  :"))
# if year%4==0:
#     print("Year is leap year")
# else:
#     print("Year is not leap year")

# w.a.p to create a login systems via its email and password if user enter wrong password return wrong credentials if enter right email and password logged in successfully in systems 

# email=input("Enter a Email :")
# password=input("Enter a Password :")

# if email=='developer36@gmail.com' and password=='dev123456':
#     print("You are Logged in as developers")
# else:
#     print("Your credentials are wrong try again")
    

# age=int(input("Enter your age :"))
# if age>=18:
#     print("i am eligible for voting")
# else:
#     print("i am not eligible for voting")


# if elif else : 
# if is executed condition is true
# elif is check multiple true condition when condition is false else is executed  

# syntax :
# if condition:
#     statements
# elif condition:
#     statements
# elif condition:
#     statements
# else:
#     statements

# a=int(input("Enter a values :"))
# b=int(input("Enter b values :"))

# if a>b:
#     print("a is greater than b")
# elif b>a:
#     print("b is greater than a")
# else:
#     print("a and b is equal")


# w.a.p to check max numbers among three number

# n1=int(input("Enter N1 values :"))
# n2=int(input("Enter N2 values :"))
# n3=int(input("Enter N3 values :"))

# if n1>n2 and n2>n3:
#     print("N1 is Max Numbers")
# elif n2>n3 and n2>n1:
#     print("N2  is Max Numbers")
# elif n3>n1 and n3>n2:
#     print("n3 is Max Numbers")
# else:
#     print("something went wrong while check max numbers")
    
    
# nested if :
# nested if are used to if within another if 
# condition within another condition i.e nested conditions

# syntax 
# if condition:
#     if condition:
#         statements
# else:
#     statements

# a=10
# b=5
# if a>b:
#     if a!=0 and b!=0:
#         print("a is greater than b and both are positive numbers")
# else:
#     print("a is less than b")



# 20 task list  provided on conditional statements 

# 20 Python Programming Tasks – Conditional Statements

# Topic: Conditional Statements in Python
# Total Tasks: 20
# Difficulty: Beginner to Intermediate

# Instructions
# Solve all 20 tasks using Python.
# Use only conditional statements (if, if-else, if-elif-else, nested if).
# Do not use loops.
# Do not use list comprehensions.
# Take input from the user wherever required.
# Display appropriate output for every condition.
# Level 1: Basic Conditional Statements
# Task 1: Positive, Negative, or Zero

# Write a Python program that accepts a number from the user and checks whether it is positive, negative, or zero.

# Task 2: Even or Odd

# Write a Python program that accepts an integer and checks whether it is even or odd.

# Task 3: Voting Eligibility

# Write a Python program that accepts a person's age and checks whether the person is eligible to vote (18 years or above).

# Task 4: Greatest of Two Numbers

# Write a Python program that accepts two numbers and displays the greatest number. If both numbers are equal, display an appropriate message.

# Task 5: Divisibility Check

# Write a Python program that accepts an integer and checks whether it is divisible by both 5 and 11.

# Level 2: If-Elif-Else Statements
# Task 6: Greatest of Three Numbers

# Write a Python program that accepts three numbers and finds the greatest among them. Also handle the case where all three numbers are equal.

# Task 7: Student Grade Calculator

# Write a Python program that accepts marks from 0 to 100 and displays the grade according to the following criteria:

# Marks	Grade
# 90–100	A+
# 80–89	A
# 70–79	B
# 60–69	C
# 50–59	D
# Below 50	Fail

# Display an invalid marks message if the entered marks are outside the range.

# Task 8: Weekday Checker

# Write a Python program that accepts a number from 1 to 7 and displays the corresponding weekday.

# Example:

# 1 → Monday
# 2 → Tuesday
# 3 → Wednesday
# 4 → Thursday
# 5 → Friday
# 6 → Saturday
# 7 → Sunday

# Display an invalid input message for any other number.

# Task 9: Month Checker

# Write a Python program that accepts a month number (1–12) and displays the corresponding month name and number of days.

# Task 10: Electricity Bill Calculator

# Write a Python program that accepts the number of electricity units consumed and calculates the bill using the following rates:

# Units	Rate
# 0–100	₹2 per unit
# 101–200	₹3 per unit
# 201–300	₹5 per unit
# Above 300	₹7 per unit

# For this task, apply the rate to all units consumed in the selected slab. Display the total bill.

# Level 3: Nested Conditional Statements
# Task 11: Login Authentication

# Write a Python program that asks the user to enter a username and password.

# If the username is correct, check the password.
# If both are correct, display "Login Successful".
# If the username is incorrect, display "Invalid Username".
# If the password is incorrect, display "Invalid Password".

# Use the following credentials:

# Username: admin
# Password: python123
# Task 12: ATM Withdrawal

# Write a Python program that accepts the account balance and withdrawal amount.

# Conditions:

# Check whether the withdrawal amount is positive.
# Check whether the withdrawal amount is a multiple of 100.
# Check whether sufficient balance is available.
# If all conditions are satisfied, display the remaining balance.
# Task 13: Triangle Validity Checker

# Write a Python program that accepts three angles of a triangle.

# Check whether all angles are positive.
# Check whether the sum of all three angles is 180 degrees.
# If valid, display "Valid Triangle".
# Otherwise, display "Invalid Triangle".
# Task 14: Leap Year Checker

# Write a Python program that accepts a year and checks whether it is a leap year.

# Rules:

# A year divisible by 400 is a leap year.
# A year divisible by 100 but not 400 is not a leap year.
# A year divisible by 4 but not 100 is a leap year.
# All other years are not leap years.
# Task 15: Character Type Checker

# Write a Python program that accepts a single character and checks whether it is:

# An uppercase alphabet.
# A lowercase alphabet.
# A digit.
# A special character.
# Level 4: Real-World Conditional Problems
# Task 16: Simple Calculator

# Write a Python program that accepts two numbers and an operator (+, -, *, /).

# Perform the calculation based on the operator.

# Conditions:

# Handle addition, subtraction, multiplication, and division.
# Check for division by zero.
# Display an invalid operator message for unsupported operators.
# Task 17: Income Tax Calculator

# Write a Python program that accepts annual income and calculates tax using the following simplified tax slabs:

# Annual Income	Tax Rate
# Up to ₹2,50,000	0%
# ₹2,50,001–₹5,00,000	5%
# ₹5,00,001–₹10,00,000	20%
# Above ₹10,00,000	30%

# For this exercise, apply the selected slab's rate to the entire income. This is a simplified exercise, not an actual tax calculation.

# Task 18: Movie Ticket Pricing

# Write a Python program that accepts a person's age and calculates the movie ticket price.

# Conditions:

# Below 5 years: Free
# 5–12 years: ₹100
# 13–18 years: ₹150
# 19–59 years: ₹200
# 60 years and above: ₹120

# Display an invalid age message for negative ages.

# Task 19: Online Shopping Discount

# Write a Python program that accepts the total shopping amount and calculates the discount.

# Shopping Amount	Discount
# Below ₹1,000	0%
# ₹1,000–₹4,999	5%
# ₹5,000–₹9,999	10%
# ₹10,000 and above	20%

# Display:

# Original amount
# Discount percentage
# Discount amount
# Final payable amount
# Task 20: Employee Bonus Calculator

# Write a Python program that accepts an employee's salary and years of experience.

# Apply the following conditions:

# Experience below 1 year: No bonus.
# Experience from 1 to 3 years: 5% bonus.
# Experience from 4 to 6 years: 10% bonus.
# Experience above 6 years: 15% bonus.

# Also:

# Check whether salary and experience are valid.
# Calculate the bonus amount.
# Display the final salary after adding the bonus.
# Completion Checklist

# After completing all 20 tasks, you should be able to:

# Understand the if statement.
# Use if-else statements.
# Use if-elif-else statements.
# Implement nested conditional statements.
# Apply logical operators (and, or, not).
# Use comparison operators.
# Solve real-world problems using conditional statements.

# Happy Coding! 🚀


