# OOP

#access modifier 
#outer class bisa ambil data dr inner public

# __ >> private (semua ga bisa akses, cuma bisa diakses di dlm classnya)
# _ >> protected (cuma object turuanna yg bisa akses)


#ini inner clas & typenya public
class Player:
    #attribute
    name = 'john'
    __salary = 1_000_000 #klo __X, itu private, ga bisa diakses

    #method
    def get_salary(self): #self itu keseluruhan class Player
        return self.__salary # krn self itu object di dlm class, jadinya bisa akses salary

#ini outer class
player = Player() #buat object baru dr object class Player
print(f"{player.name}")

player.name = "marv"
print(f"{player.name}")

player3 = Player()
# print(player3.salary) # "has no attribute salary"


print(player.get_salary())