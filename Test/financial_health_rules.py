
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.rules.financial_health.debt_to_equity import DebtToEquityRule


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

    rule = DebtToEquityRule(1.0)

    result = rule.evaluate(
        stock,
        fundamentals,
    )

    status = "PASS" if result.passed else "FAIL"

    print()
    print("FINANCIAL HEALTH RULE TEST")
    print("-" * 70)

    print(
        f"{status} | "
        f"{result.rule_name} | "
        f"{result.message}"
    )


if __name__ == "__main__":
    main()

