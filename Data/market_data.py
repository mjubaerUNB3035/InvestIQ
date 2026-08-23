import requests
from datetime import datetime, timezone

from Model.stock import Stock
from App.config import settings


class MarketDataError(Exception):
    """Raised when market data cannot be retrieved."""


class AlphaVantageClient:

    BASE_URL = "https://www.alphavantage.co/query"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_quote(self, symbol: str) -> Stock:
        symbol = symbol.upper().strip()

        response = requests.get(
            self.BASE_URL,
            params={
                "function": "GLOBAL_QUOTE",
                "symbol": symbol,
                "apikey": self.api_key,
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        if "Error Message" in data:
            raise MarketDataError(data["Error Message"])

        if "Note" in data:
            raise MarketDataError(
                "Alpha Vantage API rate limit reached."
            )

        quote = data.get("Global Quote")

        if not quote:
            raise MarketDataError(
                f"No quote data returned for {symbol}."
            )

        try:
            return Stock(
                symbol=quote["01. symbol"],
                price=float(quote["05. price"]),
                volume=int(quote["06. volume"]),
                timestamp=datetime.now(timezone.utc),
            )

        except (KeyError, ValueError) as exc:
            raise MarketDataError(
                f"Invalid quote data received for {symbol}."
            ) from exc

    def get_fundamentals(self, symbol: str):
        symbol = symbol.upper().strip()

        response = requests.get(
            self.BASE_URL,
            params={
                "function": "OVERVIEW",
                "symbol": symbol,
                "apikey": self.api_key,
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        if "Error Message" in data:
            raise MarketDataError(data["Error Message"])

        if "Note" in data:
            raise MarketDataError(
                "Alpha Vantage API rate limit reached."
            )

        if not data or "Symbol" not in data:
            raise MarketDataError(
                f"No fundamental data returned for {symbol}."
            )

        return data

market_data_client = AlphaVantageClient(
    settings.alpha_vantage_api_key
)