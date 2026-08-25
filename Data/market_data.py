import requests
from datetime import datetime, timezone

from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals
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

    def get_fundamentals(
        self,
        symbol: str
    ) -> CompanyFundamentals:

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
            raise MarketDataError(
                data["Error Message"]
            )

        if "Note" in data:
            raise MarketDataError(
                "Alpha Vantage API rate limit reached."
            )

        if not data or "Symbol" not in data:
            raise MarketDataError(
                f"No fundamental data returned for {symbol}."
            )

        def to_float(value):
            if value in (None, "", "None", "N/A"):
                return None

            try:
                return float(value)
            except (TypeError, ValueError):
                return None

        return CompanyFundamentals(
            # Basic information
            symbol=data.get("Symbol", symbol),
            company_name=data.get("Name", ""),

            # Valuation
            market_cap=to_float(
                data.get("MarketCapitalization")
            ),
            pe_ratio=to_float(
                data.get("PERatio")
            ),
            eps=to_float(
                data.get("EPS")
            ),

            # Profitability
            revenue=to_float(
                data.get("RevenueTTM")
            ),
            profit_margin=to_float(
                data.get("ProfitMargin")
            ),
            return_on_equity=to_float(
                data.get("ReturnOnEquityTTM")
            ),

            # Financial health
            debt_to_equity=to_float(
                data.get("DebtToEquity")
            ),

            # Dividends
            dividend_yield=to_float(
                data.get("DividendYield")
            ),

            # Growth
            revenue_growth=to_float(
                data.get("QuarterlyRevenueGrowthYOY")
            ),
            earnings_growth=to_float(
                data.get("QuarterlyEarningsGrowthYOY")
            ),
            eps_growth=None,
        )


market_data_client = AlphaVantageClient(
    settings.alpha_vantage_api_key
)