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

    def get_quotes(self, stock_symbol : str, start_date : datetime | None = None, end_date : datetime | None = None) -> list[StockQuote]:
        symbol = stock_symbol.upper().strip()
        if start_date and end_date and start_date > end_date: 
            raise ValueError("Start Date Exceeds End Date.")
        
        with sqlite3.connect(self.database_path) as conn:
            query = "SELECT * FROM stock_quotes WHERE symbol = ?"
            parameters = [symbol]

            if start_date is not None and end_date is not None:
                query += " AND timestamp >= ? AND timestamp <= ?"
                start_date.isoformat()
                end_date.isoformat()
                parameters.append(start_date)
                parameters.append(end_date)
            elif start_date is not None:
                query += " AND timestamp >= ?"
                start_date.isoformat()
                parameters.append(start_date)
            elif end_date is not None:
                query += " AND timestamp <= ?"
                end_date.isoformat()
                parameters.append(end_date)
            query += " ORDER BY timestamp DESC"

            cursor = conn.cursor()
            cursor.execute(query, parameters)
            
            stored_quotes = cursor.fetchall()
            stored_quotes_list = []
            for quote in stored_quotes:
                new_quote = StockQuote(quote[1], quote[2], quote[3], datetime.fromisoformat(quote[4]))
                stored_quotes_list.append(new_quote)
            return stored_quotes_list