
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.results import ScreeningResult
from Screener.stock_screener import StockScreener


class ScreeningService:
    """
    Screens multiple stocks using the StockScreener engine.
    """

    def __init__(self, screener: StockScreener):
        self.screener = screener

    def screen_stocks(
        self,
        stocks: list[tuple[Stock, CompanyFundamentals]],
    ) -> list[ScreeningResult]:

        results: list[ScreeningResult] = []

        for stock, fundamentals in stocks:

            result = self.screener.screen(
                stock,
                fundamentals,
            )

            results.append(result)

        return results

    def get_passing_stocks(
        self,
        results: list[ScreeningResult],
    ) -> list[ScreeningResult]:

        return [
            result
            for result in results
            if result.passed
        ]

    def rank_results(
        self,
        results: list[ScreeningResult],
    ) -> list[ScreeningResult]:

        return sorted(
            results,
            key=lambda result: result.score,
            reverse=True,
        )

