# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Vehicle and Car (Single Inheritance))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Wednesday, December 16, 2026 at 1:16 PM

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Brand", self.brand)


class car(Vehicle):
    def __init__(self, brand, model):
        Vehicle.__init__(self, brand)
        self.model = model

    def show_model(self):
        print("Model", self.model)

car = car("Toyota", "Fortuner")

car.show_brand()
car.show_model()

