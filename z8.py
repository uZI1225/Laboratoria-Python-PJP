slowo = input("Podaj słowo: ")
licznik_samoglosek = 0
samogloski = "aeiouy"

for litera in slowo.lower():
    if litera in samogloski:
        licznik_samoglosek += 1

print(f"Liczba samogłosek: {licznik_samoglosek}")