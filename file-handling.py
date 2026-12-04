# open(file name, mode)
# mode: r (read), w(write), a(append)
# write itu nimap isi lama, append itu nambahin

file = open("dummy-file/shop-list.txt", "r") #create connection ke file

content = file.read()
#return isi file as a string

file.close() #penting

print(content)
print(repr(content))
#return raw contentnya

items = content.split("\n")
items.sort()

print(items)

#--------------
file2 = open("dummy-file/catatan.txt", "w")

file2.write("first row\n")
file2.write("sec row\n")

file2.close()


file2 = open("dummy-file/catatan.txt", "a")
file2.write("\nbaris ketiga")
file2.close()

# ----------------------
# as f = nama variablenya f
# pake with lbh aman, steelah run lsg diclose
with open("dummy-file/catatan.txt", "r", encoding="utf-8") as f:
    content2 = f.readlines() #semua baris diubah jd list 
    print(content2)