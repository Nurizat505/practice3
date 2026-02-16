def add_all(*numbers):
    print(sum(numbers))

add_all(1, 2, 3, 4)

def show(*args):
    for arg in args:
        print(arg)

show("Python", "Java", "C++")

def show_info(**info):
    for key, value in info.items():
        print(key, value)

show_info(name="Nuri", age=16)

def example(*args, **kwargs):
    print(args)
    print(kwargs)

example(1, 2, name="Ali")

def multiply_all(*nums):
    result = 1
    for n in nums:
        result *= n
    return result

print(multiply_all(2, 3, 4))
