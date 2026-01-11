class KnihaRepository:
    def __init__(self, db_instance):
        self.db = db_instance

    def pridej_knihu_s_autory(self, nazev, cena, zanr, seznam_id_autoru):
        cursor = self.db.get_cursor()
        try:
            # Vložení knihy
            query_kniha = "INSERT INTO knihy (nazev, cena, zanr, dostupna) VALUES (%s, %s, %s, 1)"
            cursor.execute(query_kniha, (nazev, cena, zanr))
            novy_id_knihy = cursor.lastrowid

            # Vložení vazeb do M:N tabulky
            query_vazba = "INSERT INTO kniha_autor (kniha_id, autor_id) VALUES (%s, %s)"
            for autor_id in seznam_id_autoru:
                cursor.execute(query_vazba, (novy_id_knihy, autor_id))
            
            self.db.connection.commit() # Potvrzení změn
            print("Kniha úspěšně přidána.")

        except Exception as e:
            self.db.connection.rollback() # Vrácení změn při chybě
            print(f"CHYBA při vkládání: {e}")



class VypujckaRepository:
    def __init__(self, db_instance):
        self.db = db_instance

    def vytvorit_vypujcku(self, id_ctenar, id_kniha):
        cursor = self.db.get_cursor()
        try:
            self.db.connection.start_transaction() # Začátek transakce

            # Kontrola dostupnosti (SELECT)
            cursor.execute("SELECT dostupna FROM knihy WHERE id = %s", (id_kniha,))
            result = cursor.fetchone()
            if not result or result['dostupna'] == 0:
                raise Exception("Kniha není dostupná nebo neexistuje!")

            # Vytvoření výpůjčky (INSERT)
            cursor.execute(
                "INSERT INTO vypujcky (ctenar_id, kniha_id, datum_vypujcky) VALUES (%s, %s, NOW())",
                (id_ctenar, id_kniha)
            )

            # Aktualizace stavu knihy (UPDATE)
            cursor.execute("UPDATE knihy SET dostupna = 0 WHERE id = %s", (id_kniha,))

            self.db.connection.commit() # Vše se uloží jen pokud nenastala chyba
            print("Výpůjčka provedena.")

        except Exception as e:
            self.db.connection.rollback() # Pokud cokoliv selže, vrátíme databázi do původního stavu
            print(f"CHYBA TRANSAKCE: {e}")


def generuj_report(self):
        cursor = self.db.get_cursor()
        # Spojení 3 tabulek + agregace (COUNT, SUM)
        sql = """
        SELECT c.jmeno, COUNT(v.id) as pocet_vypujcek, SUM(k.cena) as hodnota_knih
        FROM ctenari c
        JOIN vypujcky v ON c.id = v.ctenar_id
        JOIN knihy k ON v.kniha_id = k.id
        GROUP BY c.id
        """
        cursor.execute(sql)
        results = cursor.fetchall()
        
        print(f"{'Jméno':<20} | {'Počet':<10} | {'Hodnota':<10}")
        print("-" * 45)
        for row in results:
            print(f"{row['jmeno']:<20} | {row['pocet_vypujcek']:<10} | {row['hodnota_knih']:<10}")