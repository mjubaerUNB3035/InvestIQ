
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.stock_screener import StockScreener
from Screener.screening_service import ScreeningService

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


def create_stock(
    symbol,
    company_name,
    market_cap,
    pe_ratio,
    eps,
    revenue,
    profit_margin,
    roe,
    debt_to_equity,
    dividend_yield,
    revenue_growth,
    earnings_growth,
    eps_growth,
):
    stock = Stock(
        symbol=symbol,
        price=100.0,
        volume=1_000_000,
        timestamp=None,
    )

    fundamentals = CompanyFundamentals(
        symbol=symbol,
        company_name=company_name,

        market_cap=market_cap,
        pe_ratio=pe_ratio,
        eps=eps,

        revenue=revenue,
        profit_margin=profit_margin,
        return_on_equity=roe,

        debt_to_equity=debt_to_equity,
        dividend_yield=dividend_yield,

        revenue_growth=revenue_growth,
        earnings_growth=earnings_growth,
        eps_growth=eps_growth,
    )

    return stock, fundamentals


def main():

    # -------------------------------------------------
    # Create the screening engine
    # -------------------------------------------------

    screener = StockScreener(
        create_rules()
    )

    # -------------------------------------------------
    # Create the multi-stock screening service
    # -------------------------------------------------

    service = ScreeningService(
        screener
    )

    # -------------------------------------------------
    # Create several test stocks
    # -------------------------------------------------

    stocks = [

        # Strong company
        create_stock(
            "STRONG",
            "Strong Test Company",
            50_000_000_000,
            20.0,
            5.0,
            10_000_000_000,
            0.20,
            0.18,
            0.50,
            0.03,
            0.164,
            0.287,
            0.15,
        ),

        # Medium company
        create_stock(
            "MEDIUM",
            "Medium Test Company",
            20_000_000_000,
            28.0,
            3.0,
            8_000_000_000,
            0.12,
            0.16,
            0.80,
            0.025,
            0.08,
            0.06,
            0.07,
        ),

        # Weak company
        create_stock(
            "WEAK",
            "Weak Test Company",
            5_000_000_000,
            45.0,
            1.0,
            10_000_000_000,
            0.05,
            0.08,
            2.00,
            0.01,
            0.02,
            0.01,
            0.00,
        ),
    ]

    # -------------------------------------------------
    # Screen all stocks
    # -------------------------------------------------

    results = service.screen_stocks(
        stocks
    )

    # -------------------------------------------------
    # Display results
    # -------------------------------------------------

    print()
    print("MULTI-STOCK SCREENING")
    print("=" * 80)

    for result in results:

        status = (
            "PASS"
            if result.passed
            else "FAIL"
        )

        print(
            f"{result.symbol:10} | "
            f"{status:4} | "
            f"Score: {result.score:6.2f}%"
        )

    # -------------------------------------------------
    # Show only passing stocks
    # -------------------------------------------------

    passing = service.get_passing_stocks(
        results
    )

    print()
    print("PASSING STOCKS")
    print("-" * 80)

    for result in passing:
        print(
            f"{result.symbol} | "
            f"{result.score:.2f}%"
        )

    # -------------------------------------------------
    # Rank all stocks
    # -------------------------------------------------

    ranked = service.rank_results(
        results
    )

    print()
    print("RANKED STOCKS")
    print("-" * 80)

    for position, result in enumerate(
        ranked,
        start=1,
    ):
        print(
            f"{position}. "
            f"{result.symbol} | "
            f"{result.score:.2f}%"
        )


if __name__ == "__main__":
    main()

