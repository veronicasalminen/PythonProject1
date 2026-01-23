# Användare behöver skriva in tal som programmet ska räkna ihop summan av
from itertools import count

print("Fyll i 3 tal")
t1 = int(input("Skriv in ett tal här:"))
t2 = int(input("Skriv in ett tal här:"))
t3 = int(input("Skriv in ett tal här:"))


summa = int(t1) + int(t2) + int(t3)
print("Summan av talen blir", summa)

print(" ")

# Uppgift 2, Programmet ska tala om vilket som är det största talet

if t1 > t2 and t1 > t3:
    biggestnumber = t1
elif t2 > t1 and t2 > t3:
    biggestnumber = t2
else:
    biggestnumber = t3

print("Det största talet är tal:", biggestnumber)

print(" ")

# Uppgift 3,  Programmet ska tala om ifall två av talen är lika, eller alla tre är lika.


