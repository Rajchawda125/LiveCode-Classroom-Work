# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Book Information)
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Wednesday, December 9, 2026 at 1:27 PM

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print(self.title, self.author, self.price)

b1 = Book("Python","raj",400)
b2 = Book("java","Aman",500)
b3 = Book("c++","priya", 200)

b1.display()
b2.display()
b3.display()