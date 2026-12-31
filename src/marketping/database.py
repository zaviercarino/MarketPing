import sqlite3
from datetime import datetime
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

    def get_quotes(self, stock_symbol : str) -> list[StockQuote]:
        symbol = stock_symbol.upper().strip()
        with sqlite3.connect(self.database_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                            SELECT * FROM stock_quotes WHERE symbol = ? ORDER BY timestamp DESC;
                            """,
                           (symbol,))
            stored_quotes = cursor.fetchall()
            stored_quotes_list = []
            for quote in stored_quotes:
                new_quote = StockQuote(quote[1], quote[2], quote[3], datetime.fromisoformat(quote[4]))
                stored_quotes_list.append(new_quote)
            return stored_quotes_list