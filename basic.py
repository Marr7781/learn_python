# input & f string
# name = input('whos ur name?')

# print(f"ur name is {name} right?")


#! FUNCTION

def calc(benar, total):
    if total == 0:
        return 0
    elif total == 1:
        return 1
    else: 
        return benar / total

skor = calc(45,50)
print(skor)

#? default parameter value

#disc punya defualt value 10, klo ga diinut discnya, berarit pake 10
def price(amount, disc = 10):
    return 

price(5)
price(20, 15) #defualtnya dr disc bisa ditimpa 

#! FOR LOOP

buah = ["apel", "jeruk", "mangga"]
for b in buah:
    print(f"aku suka {b}")


for i in range(1,10,4):
    print(i)

#range(start,stop,step),stop ga include, ini sifatnya nilai bukan index
# stop wajib ada
print(list(range(5,50,15)))


#iteration dictionary

data = {"nama": "jack", "age": "stone age"}

for key, value in data.items():
    print(f"{key} = {value}")


#! TYPE CONVERSION
print("TYPE CONVERSION")

#cek data type
data1 = 3.14
print(type(data1))

# konversi: int(), float(), str(), bool(), list()
# tuple(), dict()