import sqlite3

class MarketDatabase:
    def __init__(self, db_path : str):
        self.database_path = db_path

    def initialize_database(self):
        with sqlite3.connect(self.database_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS stock_quotes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT NOT NULL,
                    price REAL NOT NULL,
                    previous_close REAL NOT NULL,
                    timestamp TEXT NOT NULL
                )
                """)