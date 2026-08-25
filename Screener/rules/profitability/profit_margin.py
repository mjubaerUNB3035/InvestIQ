from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class ProfitMarginRule(ScreeningRule):

    def __init__(self, minimum_margin: float):
        self.minimum_margin = minimum_margin

    @property
    def name(self) -> str:
        return "Profit Margin"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        margin = fundamentals.profit_margin

        if margin is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_margin,
                message="Profit margin is unavailable.",
            )

        passed = margin >= self.minimum_margin

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=margin,
            expected_value=self.minimum_margin,
            message=(
                f"Profit margin {margin:.2%} meets the minimum."
                if passed
                else
                f"Profit margin {margin:.2%} is below the "
                f"minimum of {self.minimum_margin:.2%}."
            ),
        )