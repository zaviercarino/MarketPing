import finnhub
import os
from datetime import datetime
from .models import StockQuote
from dotenv import load_dotenv

load_dotenv()

data_key = os.getenv("MARKET_DATA_API_KEY")

class MarketDataClient():
    def __init__(self):
        self.client = finnhub.Client(data_key)

    def get_quote(self, symbol: str) -> StockQuote:
        data_dict = self.client.quote(symbol)
        stock_quote = StockQuote(symbol, data_dict["c"], data_dict["pc"], datetime.fromtimestamp(data_dict["t"]))

        return stock_quote