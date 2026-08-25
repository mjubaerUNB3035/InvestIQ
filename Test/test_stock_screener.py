from datetime import datetime, timezone

from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.rules.valuation.pe_ratio import PERatioRule
from Screener.rules.valuation.market_cap import MarketCapRule
from Screener.rules.profitability.profit_margin import ProfitMarginRule
from Screener.rules.profitability.roe import ReturnOnEquityRule
from Screener.rules.financial_health.debt_to_equity import DebtToEquityRule


def main():

    stock = Stock(
        symbol="AAPL",
        price=309.35,
        volume=46876815,
        timestamp=datetime.now(timezone.utc),
    )

    fundamentals = CompanyFundamentals(
        symbol="AAPL",
        company_name="Apple Inc.",
        market_cap=4_514_709_504_000,
        pe_ratio=35.72,
        eps=8.66,
        revenue=466_822_988_000,
        profit_margin=0.276,
        return_on_equity=1.488,
        debt_to_equity=None,
        dividend_yield=0.0034,
    )

    rules = [
        PERatioRule(30),
        MarketCapRule(10_000_000_000),
        ProfitMarginRule(0.10),
        ReturnOnEquityRule(0.15),
        DebtToEquityRule(1.0),
    ]

    print()
    print("=" * 70)
    print("AAPL SCREENING RULES")
    print("=" * 70)

    for rule in rules:

        result = rule.evaluate(
            stock,
            fundamentals,
        )

        status = "PASS" if result.passed else "FAIL"

        print(f"{status:<6} | {result.rule_name}")
        print(f"       {result.message}")
        print()

    print("=" * 70)


if __name__ == "__main__":
    main()