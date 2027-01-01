from .models import StockQuote, PriceAlert, AlertType

class AlertEngine:
    def evaluate_alert(self, price_alert : PriceAlert, stock_quote : StockQuote) -> bool:
        if price_alert.active == False: return False
        if price_alert.symbol != stock_quote.symbol: return False

        if price_alert.alert_type == AlertType.PRICE_ABOVE:
            return price_alert.threshold < stock_quote.price
        if price_alert.alert_type == AlertType.PRICE_BELOW:
            return price_alert.threshold > stock_quote.price
        if stock_quote.percentage_change is None:
            return False
        if price_alert.alert_type == AlertType.PERCENTAGE_ABOVE:
            return  price_alert.threshold < stock_quote.percentage_change
        if price_alert.alert_type == AlertType.PERCENTAGE_BELOW:
            return price_alert.threshold > stock_quote.percentage_change
        return False
