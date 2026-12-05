sku = "PRD-2026-JKT-0089"

print(sku[4:8])

berita = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8"]
print(berita[3:6])

sandi = "xNxOxHxTxYxPx"
print(sandi[-2::-2])

antrean = ["Andi", "Budi", "Citra", "Deni"]

antrean[2:2] = ["VIP1", "VIP2"]
print(antrean)

#-------------------

with open("dummy-file/experiment_log.txt", "w") as f:
    f.write("epoch=1 | loss=0.8421 | acc=0.61" \
    "\nepoch=2 | loss=0.5190 | acc=0.78")

with open("dummy-file/experiment_log.txt", "a") as f:
    f.write("\nepoch=3 | loss=0.3412 | acc=0.86")

with open("dummy-file/experiment_log.txt", "r") as f:
    content = f.readlines() #buat list baru
    bol = lambda x: True if x >= 0.78 else False
    for line in content:
        clean_content = line.strip().split("|")
        num = float(clean_content[2].split("=")[1])
        ans = bol(num)
        print(ans)
        
#? ---------------------------------
from pathlib import Path

dat = Path("metadata")

list = []

for file in dat.glob("*"):
    text_content = file.read_text(encoding="utf-8")

    if file.is_file():
        list.append({
            "file_name": file.name,
            "text_content": text_content,
            "character_sum": len(text_content)
        })

for x in list:
    print(x)










