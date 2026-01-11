Systém pro správu školní knihovny

Tato aplikace slouží k evidenci knih, autorů, čtenářů a výpůjček. Projekt je vytvořen v jazyce Python a využívá relační databázi MySQL. Architektura aplikace je postavena na návrhovém vzoru Repository Pattern (D1).

Aplikace splňuje požadavky na transakční zpracování, pokročilé reporty a import dat z externích souborů.
Požadavky na systém

Pro spuštění aplikace je nutné mít nainstalováno:

    Python 3.8 nebo novější.

    MySQL Server (doporučeno využití balíčku XAMPP pro lokální vývoj, případně přístup k síťové databázi).

    Knihovna mysql-connector-python.

Instalace a nastavení

Postupujte podle následujících kroků pro zprovoznění aplikace na vašem počítači.
1. Příprava databáze

Aplikace vyžaduje specifickou strukturu databáze. SQL skript pro její vytvoření naleznete v tomto repozitáři.

    Spusťte MySQL server (např. přes XAMPP Control Panel).

    Otevřete databázového klienta (např. phpMyAdmin na adrese http://localhost/phpmyadmin).

    Vytvořte novou databázi s názvem: skolni_knihovna.

        Doporučené kódování: utf8mb4_czech_ci.

    Naimportujte strukturu databáze:

        Otevřete soubor doc/database.sql z tohoto projektu.

        Zkopírujte jeho obsah do SQL konzole v phpMyAdminu (nebo využijte funkci Import) a skript spusťte.

2. Instalace závislostí

Otevřete příkazový řádek (terminál) v kořenové složce projektu a nainstalujte ovladač pro MySQL:
Bash

pip install mysql-connector-python

3. Konfigurace připojení

Údaje pro připojení k databázi jsou uloženy v externím konfiguračním souboru.

    Přejděte do složky config.

    Otevřete soubor config.json.

    Upravte hodnoty podle vašeho prostředí.

Příklad pro lokální XAMPP:
JSON

{
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "skolni_knihovna"
}

Příklad pro školní síťový server:
JSON

{
    "host": "192.168.1.50",
    "user": "vase_skolni_jmeno",
    "password": "vase_skolni_heslo",
    "database": "vase_pridelena_db"
}

Spuštění aplikace

Hlavním vstupním bodem aplikace je skript main.py umístěný ve složce zdrojových kódů.

    Otevřete terminál.

    Přejděte do složky src:
    Bash

cd src

Spusťte aplikaci:
Bash

    python main.py

Ovládání a funkce

Aplikace je ovládána přes konzolové menu. Zahrnuje následující klíčové funkce vyžadované zadáním:

    Přidání knihy (Složitý formulář): Umožňuje vložit knihu a zároveň ji propojit s více autory (zápis do tabulek knihy a kniha_autor).

    Vytvoření výpůjčky (Transakce): Zajišťuje atomickou operaci. Vytvoří záznam o výpůjčce a zároveň označí knihu jako nedostupnou. Pokud jedna část selže, neuloží se nic.

    Generování reportu: Zobrazí agregovaná data (statistiky výpůjček) získaná spojením tří tabulek (ctenari, vypujcky, knihy).

    Import dat: Umožňuje hromadné nahrání autorů ze souboru JSON (umístěn v data/autori.json).
