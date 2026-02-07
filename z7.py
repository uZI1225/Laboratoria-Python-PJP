while True:
    komenda = input("Podaj komendę: ")

    if komenda == "koniec":
        break

    if komenda.startswith("#"):
        continue

    print(f"Wykonuję: {komenda}")