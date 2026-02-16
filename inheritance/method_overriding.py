class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

Dog().speak()


class Person:
    def work(self):
        print("Working")

class Student(Person):
    def work(self):
        print("Studying")

Student().work()


class Vehicle:
    def move(self):
        print("Vehicle moves")

class Car(Vehicle):
    def move(self):
        print("Car drives")

Car().move()


class Shape:
    def draw(self):
        print("Shape")

class Circle(Shape):
    def draw(self):
        print("Circle")

Circle().draw()


class Phone:
    def call(self):
        print("Phone calling")

class Smartphone(Phone):
    def call(self):
        print("Smartphone calling")

Smartphone().call()
