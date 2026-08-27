
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals

from Screener.results import RuleResult, ScreeningResult
from Screener.rules.base import ScreeningRule


class StockScreener:
    """
    Runs multiple screening rules against a single stock.
    """

    def __init__(self, rules: list[ScreeningRule]):
        self.rules = rules

    def screen(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> ScreeningResult:

        results: list[RuleResult] = []

        # Run every rule against the stock.
        for rule in self.rules:
            result = rule.evaluate(
                stock,
                fundamentals,
            )

            results.append(result)

        # Count how many rules passed.
        passed_rules = sum(
            1
            for result in results
            if result.passed
        )

        total_rules = len(results)

        # Calculate percentage score.
        if total_rules == 0:
            score = 0.0
        else:
            score = (
                passed_rules / total_rules
            ) * 100

        # A stock passes the complete screen
        # only when every rule passes.
        passed = (
            total_rules > 0
            and passed_rules == total_rules
        )

        return ScreeningResult(
            symbol=stock.symbol,
            passed=passed,
            score=score,
            rules=results,
        )

