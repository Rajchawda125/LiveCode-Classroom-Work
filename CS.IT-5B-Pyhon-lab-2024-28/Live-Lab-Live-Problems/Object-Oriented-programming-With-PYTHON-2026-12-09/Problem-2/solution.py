# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Personal Introduction)
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Wednesday, December 9, 2026 at 1:37 PM

class Person:
    def __init__(self, name, city):
        self.name = name
        self.city = city

    def introduce(self):
        print("My name is", self.name, " and I live in", self.city)

p1 = Person("raj", "indore")
p1.introduce()