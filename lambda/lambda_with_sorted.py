nums = [5, 2, 8, 1]
print(sorted(nums, key=lambda x: x))

print(sorted(nums, key=lambda x: -x))

words = ["hi", "python", "cat"]
print(sorted(words, key=lambda x: len(x)))

data = [(1, 3), (2, 1), (4, 2)]
print(sorted(data, key=lambda x: x[1]))

words = ["apple", "banana", "kiwi"]
print(sorted(words, key=lambda x: x[-1]))
