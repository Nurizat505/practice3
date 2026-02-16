nums = [1, 2, 3, 4]
print(list(map(lambda x: x*x, nums)))

nums = [5, 6, 7]
print(list(map(lambda x: x*2, nums)))

nums = [1, 2, 3]
print(list(map(lambda x: str(x), nums)))

nums = [10, 20, 30]
print(list(map(lambda x: x+10, nums)))

words = ["hi", "hello", "python"]
print(list(map(lambda x: len(x), words)))
