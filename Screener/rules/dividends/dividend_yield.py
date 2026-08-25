
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class DividendYieldRule(ScreeningRule):
    """
    Checks whether dividend yield meets the required minimum.
    """

    def __init__(self, minimum_yield: float):
        self.minimum_yield = minimum_yield

    @property
    def name(self) -> str:
        return "Dividend Yield"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        dividend_yield = fundamentals.dividend_yield

        if dividend_yield is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_yield,
                message="Dividend yield data is unavailable.",
            )

        passed = dividend_yield >= self.minimum_yield

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=dividend_yield,
            expected_value=self.minimum_yield,
            message=(
                f"Dividend yield is {dividend_yield:.2%}; "
                f"required minimum is {self.minimum_yield:.2%}."
            ),
        )

