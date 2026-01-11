# src/models.py

class Autor:
    def __init__(self, id, jmeno, narozen):
        self.id = id
        self.jmeno = jmeno
        # Pokud je 'narozen' už objekt data z DB, necháme ho, jinak převedeme na string
        self.narozen = str(narozen)

    def __str__(self):
        return f"{self.jmeno} (*{self.narozen})"


class Kniha:
    def __init__(self, id, nazev, cena, dostupna, zanr, autori=None):
        self.id = id
        self.nazev = nazev
        self.cena = float(cena)
        # Převedeme 1/0 z databáze na True/False
        self.dostupna = bool(dostupna)
        self.zanr = zanr
        # Kniha může mít seznam autorů (vazba M:N), defaultně prázdný seznam
        self.autori = autori if autori is not None else []

    def __str__(self):
        stav = "Skladem" if self.dostupna else "Půjčeno"
        return f"[{self.id}] {self.nazev} - {self.cena} Kč ({stav})"


class Ctenar:
    def __init__(self, id, jmeno, email):
        self.id = id
        self.jmeno = jmeno
        self.email = email

    def __str__(self):
        return f"{self.jmeno} <{self.email}>"


class Vypujcka:
    def __init__(self, id, id_ctenar, id_kniha, datum_vypujcky, datum_vraceni=None):
        self.id = id
        self.id_ctenar = id_ctenar
        self.id_kniha = id_kniha
        self.datum_vypujcky = datum_vypujcky
        self.datum_vraceni = datum_vraceni