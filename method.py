# ! MAPPING -------------

# map(function, collection) = Applies a given function to 
# all items in a collection


celcius = [0.0, 10.0, 27.0, 33.5]

kelvin = list(map(lambda x: x + 273, celcius))

print(kelvin)


#! FILTER ---------------

# filter(condition, collection) = return all elements 
# that pass a condition

grades = [91, 82, 73, 100, 68]
passing_grades = list(filter(lambda x: x > 80, grades))
print(passing_grades)


#! .strip() -----------------------------------------
# Menghapus karakter whitespace (spasi, \n, \t, \r) di awal 
# dan akhir string, lalu mengembalikan string baru.

# mereturn value baru, jd hrs diassign variable

#! .split() ---------------------------------------
# Memecah satu string menjadi list baru berisi potongan-potongan
# string berdasarkan karakter/substring pemisah sep.

# returnnya list baru

#! .sort() --------------------------
# Mengurutkan elemen-elemen di dalam sebuah list secara 
# langsung di tempat (in-place) dan mengembalikan None

# bisa sort str, int, list dll

#! .join()
#method utk gabungan list/tuple

x = ["1", "2", "3"]
print(", ".join(x))
#di setiap elemen yg ada di list, kita join, tp tmabahkan ", "
# cuma bisah join yg string aja


#? note: .strip(), .split(), int(), float() return value baru
#bukan lsg ubah variablenya