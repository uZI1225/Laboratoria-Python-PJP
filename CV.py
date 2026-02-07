imie_nazwisko = input("Podaj imię i nazwisko: ")
email = input("Podaj adres e-mail: ")
telefon = input("Podaj numer telefonu: ")
podsumowanie = input("Napisz krótkie podsumowanie zawodowe (jedno zdanie): ")

print("Wymień trzy kluczowe umiejętności:")
umiejetnosc1 = input("1: ")
umiejetnosc2 = input("2: ")
umiejetnosc3 = input("3: ")

print("\n" + "="*30)
print(f"CV: {imie_nazwisko}")
print("="*30)

print("Kontakt:")
print(f"E-mail: {email}")
print(f"Telefon: {telefon}")

print("-" * 20)
print("Podsumowanie:")
print(podsumowanie)

print("-" * 20)
print("Umiejętności:")
print(f"- {umiejetnosc1}")
print(f"- {umiejetnosc2}")
print(f"- {umiejetnosc3}")
print("="*30)