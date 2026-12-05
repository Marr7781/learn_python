from pathlib import Path

#membuat objek path
p = Path("dummy-file/catat2.txt")
#Path = sbg pointer

#read text
text = p.read_text(encoding="utf-8")
print(text)


print(p.exists())# cek fielnay eksis/ga, output true/false
print(p.is_file())
print(p.is_dir())
#cek p itu file atau folder

print(p.name) # namanya (catat2.txt)
print(p.stem) # nama, tanpa ekstensinya .md, dll (catat2)
print(p.suffix) # ekstensinya aja (.txt)


#!----------

new_dir = Path("pathlib-dir")
new_dir.mkdir(parents=True, exist_ok=True)
# klo parents true, >> artinya klo blm ada foldernya, buatkan
# exist_ok, >> abaikan error klo ada

x = Path("dummy-file")

leng = 0
for file in x.glob("*.txt"):
    leng += 1

print(leng)    

#? .glob
# *.md >> cari semua file yg berkestensi .md di folder ini aja
# **/*.md >> cari semua file .md di folder ini DAN juga subfolder2nya
# bagian **/*.md bisa ditulis .rglob("*.md")


# atau bisa juga
for file in x.glob("catat*"):
    print(file)

#! * = cocokkan dgn nama apa aja