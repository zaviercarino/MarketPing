from datetime import datetime
from dataclasses import dataclass
from enum import Enum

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
    def percentage_change(self) -> float | None:
        if self.previous_close == 0:
            return None
        return (self.price_change)/self.previous_close * 100

class AlertType(Enum):
    PRICE_ABOVE = "price_above"
    PRICE_BELOW = "price_below"
    PERCENTAGE_ABOVE = "percentage_above"
    PERCENTAGE_BELOW = "percentage_below"

@dataclass
class PriceAlert:
    symbol : str
    alert_type : AlertType
    threshold: float
    active: bool = True

    def __post_init__(self):
        self.symbol = self.symbol.upper().strip()
        if self.symbol == "":
            raise ValueError("Symbol is an empty value")
        if self.threshold <= 0 and self.alert_type in (AlertType.PRICE_ABOVE, AlertType.PRICE_BELOW):
            raise ValueError("Threshold is an unaccepted value")
        if not isinstance(self.alert_type, AlertType):
            raise ValueError("Alert type does not exist in available AlertTypes")