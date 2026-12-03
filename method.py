# MAPPING -------------

# map(function, collection) = Applies a given function to 
# all items in a collection


celcius = [0.0, 10.0, 27.0, 33.5]

kelvin = list(map(lambda x: x + 273, celcius))

print(kelvin)


# FILTER ---------------


# filter(condition, collection) = return all elements 
# that pass a condition

grades = [91, 82, 73, 100, 68]
passing_grades = list(filter(lambda x: x > 80, grades))
print(passing_grades)