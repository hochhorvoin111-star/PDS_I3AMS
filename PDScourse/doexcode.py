# Conditonal statement
"""
Exercise 1: Positive, Negative, or Zero
Objective: Practice if, elif, and else.

Task:
1. Ask the user to enter a number.
2. If the number is greater than 0, print "Positive".
3. If the number is less than 0, print "Negative".
4. Otherwise, print "Zero". 
"""
"""
number = float(input("Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero") """

"""
Exercise 2: Check Even or Odd
Objective: Practice the modulus operator %.

Task:
1. Ask the user to enter an integer.
2. If the number is divisible by 2, print "Even".
3. Otherwise, print "Odd".
Example output:
"""
"""
number = float(input("Enter an integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd") """

"""
Exercise 3: Check Voting Eligibility
Objective: Practice comparison operators.

Task:
1. Ask the user to enter their age.
2. If their age is 18 or older, print "You are eligible to vote."
3. Otherwise, print "You are not eligible to vote." 
"""
"""
user_age = float(input("Enter your age: "))
if user_age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
"""
"""
Exercise 4: Find the Largest Number
Objective: Practice if and else.

Task:
1. Ask the user to enter two numbers.
2. Compare the two numbers.
3. Print the larger number.
4. If both numbers are equal, print "Both numbers are equal."
"""
# Anwser
"""
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))
if number1 > number2:
    print("The largeat number is", number1)
elif number2 > number1:
    print("The largest number is", number2)
else:
    print("Both numbers are equal.")
"""
"""
score = float(input("Enter your score: "))
if score < 0 or score > 100:
    print("Invalid score!")
elif score >= 90:
    print("Your grade is A")
elif score >= 80:
    print("Your grade is B")
elif score >= 70:
    print("Your score is C")
elif score >=60:
    print("Your score is D")
else:
    print("Your score is F")
"""