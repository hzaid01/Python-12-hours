from car import car

car1 = car("Mustang", 2021, "Red", False)
car2 = car("Civic", 2020, "Blue", True)

car1.drive()
car2.stop()
car1_description = car1.description()
print(car1_description)