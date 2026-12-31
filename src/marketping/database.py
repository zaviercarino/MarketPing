import sqlite3
from .models import StockQuote

class MarketDatabase:
    def __init__(self, db_path : str):
        self.database_path = db_path

    def initialize_database(self) -> None:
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

    def insert_quote(self, stockquote : StockQuote) -> None:
        with sqlite3.connect(self.database_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                                INSERT INTO stock_quotes (symbol, price, previous_close, timestamp)
                                VALUES (?, ?, ?, ?)
                            """,
                            (stockquote.symbol, stockquote.price, stockquote.previous_close, stockquote.timestamp.isoformat())
                            )