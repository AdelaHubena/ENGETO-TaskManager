ukoly = []

def pridat_ukol(): 
    # Přidá nový úkol do seznamu. Kontroluje, aby název i popis nebyly prázdné. 
    while True:
        nazev = input("\nZadejte název úkolu: ").strip()
        if not nazev:
            print("Zadali jste prázdný vstup. Napište název úkolu znovu.")
        else:
            break

    while True:
        popis = input("Zadejte popis úkolu: ").strip()
        if not popis:
            print("Zadali jste prázdný vstup. Napište popis úkolu znovu.")
        else:
            break

    ukoly.append({"nazev": nazev, "popis": popis})
    print(f"Úkol '{nazev}' byl přidán.\n")


def zobrazit_ukoly():
    # Zobrazí všechny úkoly se seznamem názvů a popisů. Pokud jsou úkoly prázdné, vypíše zprávu.
    print("\nSeznam úkolů: ")
    if not ukoly:
        print("Seznam je prázdný. Nejsou zadány žádné úkoly.")
    else:
        for index, ukol in enumerate(ukoly, start=1):
            print(f"{index}. {ukol['nazev']} - {ukol['popis']}")


def odstranit_ukol():
    # Odstraní úkol podle čísla v seznamu. Kontroluje platnost vstupu a prázdný seznam.
    if not ukoly:
        print("\nSeznam je prázdný. Nejsou zadány žádné úkoly.")
        return
    
    zobrazit_ukoly()
    print("\nChcete-li se vrátit zpět do hlavního menu, zadejte 'q'.")
    
    while True:
        vstup = input("\nZadejte číslo úkolu, který chcete odstranit: ").strip()

        if vstup.lower() == 'q':
            print("Akce odstraňování úkolu byla zrušena.\n")
            break

        if not vstup:
            print("Zadali jste prázdný vstup. Zadejte číslo úkolu znovu.")
            continue
        
        vstup = vstup.rstrip(".") 
        
        # kontrola, zda je vstup číslo
        if vstup.isdigit():
            cislo_ukolu = int(vstup)
            if 1 <= cislo_ukolu <= len(ukoly):
                odstraneny_ukol = ukoly.pop(cislo_ukolu - 1)
                print(f"Úkol '{odstraneny_ukol['nazev']}' byl odstraněn.\n")
                break
            else:
                print("Zadali jste číslo, které neexistuje. Zadejte platné číslo úkolu nebo 'q' pro návrat.")
        else:
            print("\nNeplatný vstup. Zadejte číslo úkolu nebo 'q' pro návrat.")

def hlavni_menu():
    # Hlavní menu programu pro výběr akce: přidat, zobrazit, odstranit úkol nebo ukončit program.
    while True:
        print("\nSprávce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")
        
        while True:
            try:
                volba = int(input("Vyberte možnost (1-4): "))
                if 1 <= volba <= 4:
                    break
                else:
                    print("\nNeplatný vstup. Zadejte číslo v rozsahu 1-4.")

            except ValueError:
                print("\nNeplatný vstup. Zadejte číslo v rozsahu 1-4.")
                continue

        if volba == 1:
            pridat_ukol()
        elif volba == 2:
            zobrazit_ukoly()
        elif volba == 3:
            odstranit_ukol()
        elif volba == 4:
            print("\nKonec programu.")
            break
hlavni_menu()