
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class EarningsGrowthRule(ScreeningRule):
    """
    Checks whether earnings growth meets the required minimum.
    """

    def __init__(self, minimum_growth: float):
        self.minimum_growth = minimum_growth

    @property
    def name(self) -> str:
        return "Earnings Growth"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        growth = fundamentals.earnings_growth

        if growth is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_growth,
                message="Earnings growth data is unavailable.",
            )

        passed = growth >= self.minimum_growth

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=growth,
            expected_value=self.minimum_growth,
            message=(
                f"Earnings growth is {growth:.2%}; "
                f"required minimum is {self.minimum_growth:.2%}."
            ),
        )

