# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Valid Integer Input (ValueError))
# Score: 1/1 (2/2 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 10:54 AM

try:
    age = int(input("Enter age:"))
    print ("age is:", age)

except ValueError:
    print("Invalid input! please enter a number.")