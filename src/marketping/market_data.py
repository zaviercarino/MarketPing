import finnhub
import os
from dotenv import load_dotenv

load_dotenv()

data_key = os.getenv("MARKET_DATA_API_KEY")

class MarketDataClient():
    def __init__(self):
        self.client = finnhub.Client(data_key)

    def get_quote(self, symbol: str) -> dict:
        data_dict = self.client.quote(symbol)
        return data_dict