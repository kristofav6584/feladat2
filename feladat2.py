szamok = []

for i in range(7):
    szam = int(input(f"Add meg a(z) {i+1}. számot: "))
    szamok.append(szam)

pozitiv = 0
negativ = 0

for szam in szamok:
    if szam > 0:
        pozitiv += 1
    elif szam < 0:
        negativ += 1

print("Pozitív számok száma:", pozitiv)
print("Negatív számok száma:", negativ)
print("Legnagyobb szám:", max(szamok))
print("Legkisebb szám:", min(szamok))