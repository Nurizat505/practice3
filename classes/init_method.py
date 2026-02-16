class Person:
    def __init__(self, name):
        self.name = name

print(Person("Nuri").name)

class Car:
    def __init__(self, brand):
        self.brand = brand

print(Car("BMW").brand)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Ali", 16)
print(s.name, s.age)

class Book:
    def __init__(self, title):
        self.title = title

print(Book("Math").title)

class Phone:
    def __init__(self, model):
        self.model = model

print(Phone("iPhone").model)
