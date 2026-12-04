# List comprehension = A concise way to create lists in Python
# Compact and easier to read than traditional loops

# format
# [expression for value in iterable if condition]

doubles = [x * 2 for x in range(1, 11)]
triple = [y * 3 for y in range(1,11)]

print(doubles)
print(triple)

fruits = ["apple", "orange", "banana"]
list = [i.upper() for i in fruits]
print(list)

num = [1, -2, 3, -4, 5, -6]

num = [x for x in num if x >= 0]
print(num)
