dodane_osoby = []

koniec = None
opcja = ""
nr1 = 1

print("Witaj w systemie kolejki!")

while koniec != True :
    
    print("")
    print("1. Dodaj osobę")
    print("2. Sprawdź aktualną kolejkę")
    print("3. Wycofaj się z kolejki")
    print("4. Obsłuż klienta")
    print("5. Wyłącz program")
    print("")

    opcja = input("Wybierz opcje: ")


    if opcja == "1" :

        print("")
        imie = input("Podaj swoje imię: ")
        imie = f"nr {nr1} - {imie}"
        dodane_osoby.append(imie)
        print(f"Twój numerek w kolejce to {nr1}.")
        nr1 += 1
        print("")


    elif opcja == "2" :

        nr3 = 1
        print("")
        for o in dodane_osoby:
            print(f"{nr3}. {o}")
            nr3 += 1
        print("")


    elif opcja == "3" :

        nr2 = 1
        potwierdzenie = ""
        print("")
        for o in dodane_osoby:
            print(f"{nr2}. {o}")
            nr2 += 1
        print("")
        usuwana = int(input("Kogo chcesz wycofać z kolejki ? (Wpisz numer osoby ale nie numer kolejki): "))
        potwierdzenie = input("Na pewno?  (Tak/Nie)  ")
        if potwierdzenie == "Tak":
            dodane_osoby.pop(usuwana - 1)
        else:
            None
        print("")


    elif opcja == "4" :

        pierwszy = dodane_osoby[0]
        print("")
        print(f"obsługujesz osobę o numerze kolejki {pierwszy}")
        dodane_osoby.remove(pierwszy)
        print("")


    elif opcja == "5" :
    
        koniec = True