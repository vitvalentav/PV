from database import Database
from repositories import KnihaRepository, VypujckaRepository
from import_data import importuj_autory

def main():
    db = Database()
    repo_knihy = KnihaRepository(db)
    repo_vypujcky = VypujckaRepository(db)

    while True:
        print("\n--- KNIHOVNA v1.0 ---")
        print("1. Přidat knihu (Složitý formulář)")
        print("2. Půjčit knihu (Transakce)")
        print("3. Report dlužníků")
        print("4. Import autorů z JSON")
        print("5. Konec")
        
        volba = input("Vyber akci: ")

        if volba == "1":
            nazev = input("Název: ")
            cena = float(input("Cena: ")) # Ošetřit, pokud uživatel zadá text!
            zanr = input("Žánr (roman/scifi...): ")
            autori = input("ID Autorů (odděl čárkou, např 1,2): ")
            seznam_autoru = [int(x) for x in autori.split(",")]
            repo_knihy.pridej_knihu_s_autory(nazev, cena, zanr, seznam_autoru)

        elif volba == "2":
            ctenar = int(input("ID Čtenáře: "))
            kniha = int(input("ID Knihy: "))
            repo_vypujcky.vytvorit_vypujcku(ctenar, kniha)

        elif volba == "3":
            repo_vypujcky.generuj_report()

        elif volba == "4":
            cesta = input("Cesta k JSON: ")
            importuj_autory(db, cesta)

        elif volba == "5":
            break
        else:
            print("Neplatná volba.")

if __name__ == "__main__":
    main()