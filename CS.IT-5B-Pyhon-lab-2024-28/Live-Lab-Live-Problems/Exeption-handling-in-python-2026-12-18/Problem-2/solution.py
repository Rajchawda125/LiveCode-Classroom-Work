# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Raising an Exception (raise))
# Score: 1/1 (3/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 11:09 AM

def check_positive(num):
    if num > 0:
        raise ValueError("number must be positive")
    else:
        print("number is posistive")

try:
    n= int(input("Enter a Number:"))
    check_positive(n)

except ValueError as e:
    print(e)

