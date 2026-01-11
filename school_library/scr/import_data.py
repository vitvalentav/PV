import json

def importuj_autory(db, soubor_json):
    try:
        with open(soubor_json, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        cursor = db.get_cursor()
        pocet = 0
        for autor in data:
            # Validace vstupu
            if 'jmeno' not in autor or 'narozen' not in autor:
                print(f"Přeskakuji neplatný záznam: {autor}")
                continue
                
            cursor.execute(
                "INSERT INTO autori (jmeno, narozen) VALUES (%s, %s)", 
                (autor['jmeno'], autor['narozen'])
            )
            pocet += 1
        
        db.connection.commit()
        print(f"Importováno {pocet} autorů.")
        
    except FileNotFoundError:
        print("Soubor nenalezen.")
    except Exception as e:
        print(f"Chyba importu: {e}")