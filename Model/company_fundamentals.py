from dataclasses import dataclass
from typing import Optional


@dataclass
class CompanyFundamentals:
    symbol: str
    company_name: str

    # Valuation
    market_cap: Optional[float]
    pe_ratio: Optional[float]
    eps: Optional[float]

    # Profitability
    revenue: Optional[float]
    profit_margin: Optional[float]
    return_on_equity: Optional[float]

    # Financial Health
    debt_to_equity: Optional[float]

    # Dividends
    dividend_yield: Optional[float]

    # Growth
    revenue_growth: Optional[float]
    earnings_growth: Optional[float]
    eps_growth: Optional[float]