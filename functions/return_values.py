def add(a, b):
    return a + b

print(add(5, 3))

def square(n):
    return n * n

print(square(4))

def check(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check(7))

def maximum(a, b):
    return max(a, b)

print(maximum(10, 20))

def create_list(n):
    return list(range(1, n+1))

print(create_list(5))
