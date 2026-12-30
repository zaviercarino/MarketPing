from datetime import datetime
from dataclasses import dataclass

@dataclass
class StockQuote:
    symbol: str
    price: float
    previous_close: float
    timestamp: datetime

    @property
    def price_change(self) -> float:
        return self.price - self.previous_close

    @property
    def percentage_change(self) -> float:
        return (self.price_change)/self.previous_close * 100