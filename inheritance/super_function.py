class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name):
        super().__init__(name)

print(Student("Nuri").name)


class Animal:
    def __init__(self, type):
        self.type = type

class Dog(Animal):
    def __init__(self, type):
        super().__init__(type)

print(Dog("Dog").type)


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)

print(Car("BMW").brand)


class Phone:
    def __init__(self, model):
        self.model = model

class Smartphone(Phone):
    def __init__(self, model):
        super().__init__(model)

print(Smartphone("iPhone").model)


class Shape:
    def __init__(self, name):
        self.name = name

class Circle(Shape):
    def __init__(self, name):
        super().__init__(name)

print(Circle("Circle").name)
