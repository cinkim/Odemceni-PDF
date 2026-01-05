
import pikepdf
import glob
from os import path
"""
Unlocks protected PDF files.
"""
list_files = glob.glob(path.join("*.pdf"))

for filename in list_files:
    try:
        with pikepdf.open(filename, allow_overwriting_input=True) as pdf:
            print(f"Soubor {filename} načten.")
            pdf.save("_ODEMČENO_"+filename)
        print(f"Soubor {filename} odemčen.")
    except Exception as p:
        with open("chyba.txt", mode="w", encoding="utf-8") as chyba:
            print(p, file=chyba)
        print(f"Soubor {filename} nejde odemknout.")
        input("Stiskem klávesy 'ENTER' ukončíte program")



input("Stiskem klávesy 'ENTER' ukončíte program")