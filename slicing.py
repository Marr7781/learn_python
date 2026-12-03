# SLICING -----------------------

num = [0,1,2,3,4]

print(num[0:4]) # ambil dr index 0 smpai sebelum index 4
# >> 0,1,2,3
print(num[:4]) #singkatan utk 0:4

print(num[1:4]) # ambil dr index 1 sampai sebelum index 4
# >> 1,2,3

# sytnaxnya: var[start : stop : step]

print(num[1:5:2]) # dr index 1, sampai index sebeleum 5, setiap 2 step
# >> 1,3

print("penanda1")

angka = [10, 20, 30, 40, 50, 60]
print(angka[-3:]) # [40,50,60] take 3 last element
print(angka[:-2]) # [10, 20, 30, 40] -> sampai sebelum -2
print(angka[::-1]) # [60, 50, 40, 30, 20, 10] -> balik urutan
print(angka[4:1:-1]) # [50, 40, 30] mundur dari indeks 4 smpai sblm 1

#kalo mau balikin arahnya pake negatif
# konsepnya gini, klo 3: itu artinya ktia cuma isi startnya aja
# stop & stepnay di skip
# ::-1, artinya stepnay mundur -1, start & stopnya diskip
# -2::-2, berarti stopnya yg diskip

# default dr start = index 0, klo stop = last index

# SLICING ASSIGNMENT
# intinya pilih rentangnya, lalu ganti rentang jd elemen lain
print("SLICING ASSIGNMENT")
data = [10, 20, 30, 40, 50]

data[1:3] = [200, 300] #10,200,300,40,50
print(data)

#trik buat sisipin elemen
data[2:2] = [25, 27, 29] # disisipin sebelum index 2

# |  "Andi"  |  "Budi"  |  "Citra"  |  "Deni"  |
# 0          1          2           3          4

# krn konsep pointer/index di pytho kek gini
# krn rentangnya 0 jd ga ganti apa2
print(data)














