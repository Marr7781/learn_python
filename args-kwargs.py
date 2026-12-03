# *agrs & *kwargs

# *args    = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
# * unpacking operator

#konsep: parameter yg masuk bakal dibuat jd tuple (*args) & dict(**kwargs)
#nama "args" boleh diganti ke nama lain

def add(*listnum):
    total = 0
    for i in listnum:
        total += i

    print(total)

add(1,2,3,4,5)

def print_address(**kwargs):
    for key in kwargs.keys():
        print(key)

    for value in kwargs.values():
        print(value)

    for key, val in kwargs.items():
        print(key, value)

print_address(state= "Virginia", street= "diamond road 123",
            province= "beijing")


#bisa dibuat def X (*args, **kwargs)
