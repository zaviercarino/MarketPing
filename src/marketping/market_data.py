import finnhub
import os

from datetime import datetime
from dotenv import load_dotenv
from finnhub.exceptions import FinnhubAPIException, FinnhubRequestException
from requests.exceptions import RequestException
from .models import StockQuote


class MarketDataClient:
    def __init__(self):
        load_dotenv()

        data_key = os.getenv("MARKET_DATA_API_KEY")

        if not data_key:
            raise ValueError("Missing Finnhub API key.")

        self.client = finnhub.Client(data_key)

    def get_quote(self, symbol: str) -> StockQuote:
        symbol = symbol.strip().upper()

        if not symbol:
            raise ValueError("Stock symbol cannot be empty.")

        try:
            data_dict = self.client.quote(symbol)

        except FinnhubAPIException as e:
            if e.status_code == 401:
                raise RuntimeError("Invalid API key.") from e

            elif e.status_code == 429:
                raise RuntimeError("API rate limit exceeded.") from e

            elif e.status_code == 400:
                raise RuntimeError("Invalid API request.") from e
            
            raise RuntimeError(f"Finnhub API error: {e.status_code}") from e
        
        except (RequestException, FinnhubRequestException) as e:
            raise RuntimeError("Failed to retrieve market data.") from e

        if data_dict["c"] == 0 and data_dict["t"] == 0:
            raise ValueError(f"Invalid symbol: {symbol}")

        return StockQuote(
            symbol=symbol,
            price=data_dict["c"],
            previous_close=data_dict["pc"],
            timestamp=datetime.fromtimestamp(data_dict["t"])
        )