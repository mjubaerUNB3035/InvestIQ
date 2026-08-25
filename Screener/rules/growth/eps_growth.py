
from Model.stock import Stock
from Model.company_fundamentals import CompanyFundamentals
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class EPSGrowthRule(ScreeningRule):
    """
    Checks whether EPS growth meets the required minimum.
    """

    def __init__(self, minimum_growth: float):
        self.minimum_growth = minimum_growth

    @property
    def name(self) -> str:
        return "EPS Growth"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        growth = fundamentals.eps_growth

        if growth is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_growth,
                message="EPS growth data is unavailable.",
            )

        passed = growth >= self.minimum_growth

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=growth,
            expected_value=self.minimum_growth,
            message=(
                f"EPS growth is {growth:.2%}; "
                f"required minimum is {self.minimum_growth:.2%}."
            ),
        )