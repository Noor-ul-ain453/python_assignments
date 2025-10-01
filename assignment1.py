#Question 1: Code Along
#Problem: Write a Python program that takes a string as input and prints out the
#following:

# Python program to reverse a string and count vowels

# Take input from user
'''text = input("Enter a string: ")

# 1. Reverse the string
reversed_text = text[::-1]

# 2. Count vowels (both upper and lowercase)
vowels = "aeiouAEIOU"
vowel_count = 0

for ch in text:
    if ch in vowels:
        vowel_count += 1

# Print results
print("Reversed string:", reversed_text)
print("Number of vowels:", vowel_count) '''


#Question 2: Hands-on Coding Project
#Problem: Create a Python program that:
#●Takes an input number from the user.
#● Checks whether the number is even or odd.
#● Prints the result.
 
# Take input from user
'''num = int(input("Enter a number: "))

# Check even or odd using conditionals
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd") '''