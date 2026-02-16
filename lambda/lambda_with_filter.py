nums = [1, 2, 3, 4, 5]
print(list(filter(lambda x: x%2==0, nums)))

print(list(filter(lambda x: x%2!=0, nums)))

nums = [3, 6, 9, 2]
print(list(filter(lambda x: x>5, nums)))

words = ["hi", "hello", "cat"]
print(list(filter(lambda x: len(x)>3, words)))

nums = [-2, -1, 0, 1, 2]
print(list(filter(lambda x: x>0, nums)))
