
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.rules.growth.revenue_growth import RevenueGrowthRule
from Screener.rules.growth.earnings_growth import EarningsGrowthRule
from Screener.rules.growth.eps_growth import EPSGrowthRule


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

        # Dividends
        dividend_yield=0.02,

        # Growth
        revenue_growth=0.164,
        earnings_growth=0.287,
        eps_growth=0.15,
    )


def main():

    stock = create_test_stock()
    fundamentals = create_test_fundamentals()

    rules = [
        RevenueGrowthRule(0.05),
        EarningsGrowthRule(0.05),
        EPSGrowthRule(0.05),
    ]

    print()
    print("GROWTH RULE TEST")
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
