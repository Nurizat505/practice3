class A:
    def method_a(self):
        print("A")

class B:
    def method_b(self):
        print("B")

class C(A, B):
    pass

obj = C()
obj.method_a()
obj.method_b()


class Person:
    def walk(self):
        print("Walk")

class Worker:
    def work(self):
        print("Work")

class Employee(Person, Worker):
    pass

e = Employee()
e.walk()
e.work()


class Animal:
    def eat(self):
        print("Eat")

class Bird:
    def fly(self):
        print("Fly")

class Eagle(Animal, Bird):
    pass

e = Eagle()
e.eat()
e.fly()


class Phone:
    def call(self):
        print("Call")

class Camera:
    def photo(self):
        print("Photo")

class Smartphone(Phone, Camera):
    pass

s = Smartphone()
s.call()
s.photo()


class Writer:
    def write(self):
        print("Write")

class Reader:
    def read(self):
        print("Read")

class Person(Writer, Reader):
    pass

p = Person()
p.write()
p.read()
