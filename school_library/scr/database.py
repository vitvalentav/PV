import mysql.connector
import json
import os

class Database:
    def __init__(self):
        self.connection = None
        self.load_config()

    def load_config(self):
        # Ošetření chyby konfigurace
        try:
            with open('../config/config.json', 'r') as f:
                config = json.load(f)
                self.connect(config)
        except FileNotFoundError:
            print("CHYBA: Konfigurační soubor nenalezen!")
            exit(1)

    def connect(self, config):
        # Ošetření chyby připojení
        try:
            self.connection = mysql.connector.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                database=config['database']
            )
        except mysql.connector.Error as err:
            print(f"CHYBA: Nepodařilo se připojit k DB: {err}")
            exit(1)

    def get_cursor(self):
        return self.connection.cursor(dictionary=True)