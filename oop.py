class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("this always running") 

    def add_one(self, num):
        sum = num + 1
        print(f"theres {sum} {self.name}, age: {self.age}")

    def get_name(self):
        return self.name

    def set_age(self, age):
        self.age = age

dog1 = Dog("david", 13)
dog1.add_one(1)

dog2 = Dog("dave", 23)
dog2.add_one(1)
print(dog2.name)

dog3 = Dog("ben", 21)
print(dog3.get_name())
dog3.set_age(12)
print(dog3.age)

print("=====")



# dog1 = object = product of class
# class Dog = class
# def ... = method

# 1. __init__ method always executed (like useEvent in react)
# 2. self is like a joint attribute between the method
# >> each method could access other method attribute

# 3. def __init__(self, name) 
# >> name act like defualt value
# >> so, its mandatory to always include them int he object
# e.g. dog1 = Dog("dave")
