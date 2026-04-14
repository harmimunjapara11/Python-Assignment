# Write a Python program to create a class and access its properties using an object.


class Student:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

s = Student("Harmi", 22, "Ahmedabad")

print("Name:", s.name)
print("Age:", s.age)
print("City:", s.city)