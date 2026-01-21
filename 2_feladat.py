"""
A program generáljon 10 darab véletlenszámot [1;3] intervallumon, 
ezeket tárolja egy listában, a lista tartalmát írja ki a képernyőre! 
A felhasználónak legyen lehetősége megadni egy számot [1;3] intervallumon, és a program törölje ennek a számnak valamennyi előfordulását a listából, 
majd írja ki a módosított listát a képernyőre! 
"""
import random as r

veletlenszamok = []

for i in range(10):
    veletlenszamok.append(r.randint(1, 3))

print(f"A gép által létrehozott számok: {veletlenszamok}")

torolni = int(input("Kérlek adj meg az [1;3] intervallumon számot, amit kitöröljek a listából! "))
if torolni in veletlenszamok:
    while torolni in veletlenszamok:
        veletlenszamok.remove(torolni)

print(f"Rendben, kitöröltem a megadott számot! {veletlenszamok}")