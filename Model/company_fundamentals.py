from dataclasses import dataclass
from typing import Optional


@dataclass
class CompanyFundamentals:
    symbol: str
    company_name: str

    market_cap: Optional[float]
    pe_ratio: Optional[float]
    eps: Optional[float]

    revenue: Optional[float]
    profit_margin: Optional[float]
    return_on_equity: Optional[float]

    debt_to_equity: Optional[float]
    dividend_yield: Optional[float]