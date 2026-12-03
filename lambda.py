# Lambda function = A small anonymous function for a one time use (throw away function)
# They take any number of arguments, but have only 1 expression
# Helps keep the namespace clean and is useful with higher-order functions
# 'sort()', 'map()', 'filter()', 'reduce()'

# lambda parameters: expression

double = lambda x: x*2
add = lambda x,y,z: x + y + z 
max_value = lambda x,y: x if x > y else y

print(double(6))
print(add(1,2,3))
print(max_value(1,2))