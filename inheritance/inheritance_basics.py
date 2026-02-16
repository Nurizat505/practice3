class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

Dog().speak()


class Person:
    def walk(self):
        print("Walking")

class Student(Person):
    pass

Student().walk()


class Vehicle:
    def move(self):
        print("Moving")

class Car(Vehicle):
    pass

Car().move()


class Shape:
    def draw(self):
        print("Drawing")

class Circle(Shape):
    pass

Circle().draw()


class Phone:
    def call(self):
        print("Calling")

class Smartphone(Phone):
    pass

Smartphone().call()
