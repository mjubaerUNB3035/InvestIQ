
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.stock_screener import StockScreener

from Screener.rules.valuation.pe_ratio import PERatioRule
from Screener.rules.valuation.market_cap import MarketCapRule

from Screener.rules.profitability.profit_margin import ProfitMarginRule
from Screener.rules.profitability.roe import ReturnOnEquityRule

from Screener.rules.financial_health.debt_to_equity import DebtToEquityRule

from Screener.rules.growth.revenue_growth import RevenueGrowthRule
from Screener.rules.growth.earnings_growth import EarningsGrowthRule
from Screener.rules.growth.eps_growth import EPSGrowthRule

from Screener.rules.dividends.dividend_yield import DividendYieldRule


def create_rules():
    """
    Creates the rules used by our screening strategy.
    """

    return [
        PERatioRule(30.0),
        MarketCapRule(10_000_000_000),

        ProfitMarginRule(0.10),
        ReturnOnEquityRule(0.15),

        DebtToEquityRule(1.0),

        RevenueGrowthRule(0.05),
        EarningsGrowthRule(0.05),
        EPSGrowthRule(0.05),

        DividendYieldRule(0.02),
    ]


def create_strong_stock():
    """
    Creates a stock that should pass every rule.
    """

    stock = Stock(
        symbol="STRONG",
        price=100.0,
        volume=1_000_000,
        timestamp=None,
    )

    fundamentals = CompanyFundamentals(
        symbol="STRONG",
        company_name="Strong Test Company",

        market_cap=50_000_000_000,
        pe_ratio=20.0,
        eps=5.0,

        revenue=10_000_000_000,
        profit_margin=0.20,
        return_on_equity=0.18,

        debt_to_equity=0.50,

        dividend_yield=0.03,

        revenue_growth=0.164,
        earnings_growth=0.287,
        eps_growth=0.15,
    )

    return stock, fundamentals


def create_weak_stock():
    """
    Creates a stock that should fail several rules.
    """

    stock = Stock(
        symbol="WEAK",
        price=100.0,
        volume=500_000,
        timestamp=None,
    )

    fundamentals = CompanyFundamentals(
        symbol="WEAK",
        company_name="Weak Test Company",

        # Fails Market Cap
        market_cap=5_000_000_000,

        # Fails P/E
        pe_ratio=45.0,

        eps=1.0,

        # Fails Profit Margin
        revenue=10_000_000_000,
        profit_margin=0.05,

        # Fails ROE
        return_on_equity=0.08,

        # Fails Debt-to-Equity
        debt_to_equity=2.0,

        # Fails Dividend Yield
        dividend_yield=0.01,

        # Fails Growth rules
        revenue_growth=0.02,
        earnings_growth=0.01,
        eps_growth=0.00,
    )

    return stock, fundamentals


def print_result(result):

    print()
    print("=" * 80)
    print(f"SYMBOL  : {result.symbol}")
    print(f"SCORE   : {result.score:.2f}%")
    print(
        f"OVERALL : {'PASS' if result.passed else 'FAIL'}"
    )

    print("-" * 80)

    for rule_result in result.rules:

        status = (
            "PASS"
            if rule_result.passed
            else "FAIL"
        )

        print(
            f"{status} | "
            f"{rule_result.rule_name} | "
            f"Actual: {rule_result.actual_value} | "
            f"Expected: {rule_result.expected_value}"
        )

        print(
            f"       {rule_result.message}"
        )


def main():

    screener = StockScreener(
        create_rules()
    )

    # Test strong stock
    strong_stock, strong_fundamentals = (
        create_strong_stock()
    )

    strong_result = screener.screen(
        strong_stock,
        strong_fundamentals,
    )

    print()
    print("STRONG STOCK TEST")
    print_result(strong_result)

    # Test weak stock
    weak_stock, weak_fundamentals = (
        create_weak_stock()
    )

    weak_result = screener.screen(
        weak_stock,
        weak_fundamentals,
    )

    print()
    print("WEAK STOCK TEST")
    print_result(weak_result)


if __name__ == "__main__":
    main()

