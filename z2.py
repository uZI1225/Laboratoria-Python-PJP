wiek = int(input("Podaj swój wiek: "))

if wiek < 13:
    print("Kategoria: dziecko")
elif wiek < 18:
    print("Kategoria: nastolatek")
elif wiek < 65:
    print("Kategoria: dorosły")
else:
    print("Kategoria: senior")