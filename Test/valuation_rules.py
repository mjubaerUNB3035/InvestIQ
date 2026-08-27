
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.rules.valuation.pe_ratio import PERatioRule
from Screener.rules.valuation.market_cap import MarketCapRule


def create_test_stock():
    return Stock(
        symbol="TEST",
        price=100.0,
        volume=1_000_000,
        timestamp=None,
    )


def create_test_fundamentals():
    return CompanyFundamentals(
        symbol="TEST",
        company_name="Test Company",

        # Valuation
        market_cap=50_000_000_000,
        pe_ratio=20.0,
        eps=5.0,

        # Profitability
        revenue=10_000_000_000,
        profit_margin=0.20,
        return_on_equity=0.18,

        # Financial Health
        debt_to_equity=0.50,

        # Dividend
        dividend_yield=0.03,

        # Growth
        revenue_growth=0.164,
        earnings_growth=0.287,
        eps_growth=0.15,
    )


def main():

    stock = create_test_stock()
    fundamentals = create_test_fundamentals()

    rules = [
        PERatioRule(30.0),
        MarketCapRule(10_000_000_000),
    ]

    print()
    print("VALUATION RULE TEST")
    print("-" * 70)

    for rule in rules:

        result = rule.evaluate(
            stock,
            fundamentals,
        )

        status = "PASS" if result.passed else "FAIL"

        print(
            f"{status} | "
            f"{result.rule_name} | "
            f"{result.message}"
        )


if __name__ == "__main__":
    main()

