def greet():
    print("Hello, welcome!")

greet()

def greet_user(name):
    print("Hello,", name)

greet_user("Nuri")

def square(num):
    print(num * num)

square(5)

def add(a, b):
    print(a + b)

add(3, 7)

def print_even(n):
    for i in range(2, n+1, 2):
        print(i)

print_even(10)
