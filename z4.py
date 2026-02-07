wzrost = int(input("Podaj wzrost w cm: "))
wiek = int(input("Podaj wiek: "))
zgoda_opiekuna = input("Czy masz zgodę opiekuna? (tak/nie): ")

if wzrost >= 140 and (wiek >= 18 or zgoda_opiekuna == "tak"):
    print("Możesz wejść!")
else:
    print("Niestety, nie spełniasz warunków.")