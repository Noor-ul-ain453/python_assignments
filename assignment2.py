'''Question 1: Variables and Data Types
Problem: Write a Python program that:
1. Accepts a string, an integer, a float, and a boolean from the user.
2. Initializes variables for each type, and prints them out.
3. Convert the string to uppercase and print it.
4. Check if the integer is even or odd and print the result.
5. Multiply the float by 2 and print the result.'''
# Question 1: Variables and Data Types

# 1. Accept inputs from the user
'''string_input = input("Enter a string: ")
integer_input = int(input("Enter an integer: "))
float_input = float(input("Enter a float number: "))
boolean_input = input("Enter a boolean value (True/False): ")

# Convert boolean input (case-insensitive) to actual Python bool
if boolean_input.lower() == "true":
    boolean_input = True
elif boolean_input.lower() == "false":
    boolean_input = False
else:
    print("Invalid boolean input! Defaulting to False.")
    boolean_input = False

# 2. Print the initialized variables
print("\n--- Variables Entered ---")
print("String:", string_input)
print("Integer:", integer_input)
print("Float:", float_input)
print("Boolean:", boolean_input)

# 3. Convert the string to uppercase and print it
print("\nUppercase String:", string_input.upper())

# 4. Check if the integer is even or odd
if integer_input % 2 == 0:
    print("The integer is Even.")
else:
    print("The integer is Odd.")

# 5. Multiply the float by 2 and print the result
print("Float multiplied by 2:", float_input * 2)  '''

'''Question 2: Operators
Problem: Write a Python program that:
1. Accepts two numbers as input from the user.
2. Performs and prints the result of all the arithmetic operations (addition,
subtraction, multiplication, division, modulus, flow division) between these
two numbers.
3. Use comparison operators to check if the first number is greater than the
second, and if they are equal.
4. Use logical operators to combine two conditions (e.g., the first number is
greater than the second, and the second number is less than 10).'''
# Question 2: Operators

# 1. Accept two numbers as input
'''num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\n--- Arithmetic Operations ---")
# 2. Perform and print arithmetic operations
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

# Handle division carefully (avoid dividing by zero)
if num2 != 0:
    print("Division:", num1 / num2)
    print("Modulus:", num1 % num2)
    print("Floor Division:", num1 // num2)
else:
    print("Division: Cannot divide by zero")
    print("Modulus: Cannot divide by zero")
    print("Floor Division: Cannot divide by zero")

print("\n--- Comparison Operators ---")
# 3. Comparison checks
print("Is first number greater than second?", num1 > num2)
print("Are both numbers equal?", num1 == num2)

print("\n--- Logical Operators ---")
# 4. Logical operation example
condition = (num1 > num2) and (num2 < 10)
print("Condition (first > second AND second < 10):", condition)  '''

'''Question 3: Loops
Problem: Write a Python program that:
1. Accepts a list of integers from the user.
2. Loops through the list and prints out each number.
3. If a number is greater than 10, skip it using the continue statement.
4. Stop the loop if the number is 20 using the break statement.
5. After the loop ends, print a message that the loop ended naturally.'''
# Question 3: Loops

# 1. Accept a list of integers from the user
user_input = input("Enter integers separated by spaces: ")

# Convert input string to a list of integers
numbers = [int(x) for x in user_input.split()]

print("\n--- Loop Output ---")

# 2. Loop through the list
for num in numbers:
    # 3. Skip numbers greater than 10
    if num > 10:
        continue
    
    # 4. Stop the loop if number is 20
    if num == 20:
        break
    
    print("Number:", num)

# 5. Print message after loop ends
print("\nThe loop has ended.")
