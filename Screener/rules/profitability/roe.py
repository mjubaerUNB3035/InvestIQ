from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class ReturnOnEquityRule(ScreeningRule):

    def __init__(self, minimum_roe: float):
        self.minimum_roe = minimum_roe

    @property
    def name(self) -> str:
        return "Return on Equity"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        roe = fundamentals.return_on_equity

        if roe is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_roe,
                message="Return on equity is unavailable.",
            )

        passed = roe >= self.minimum_roe

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=roe,
            expected_value=self.minimum_roe,
            message=(
                f"ROE {roe:.2%} meets the minimum."
                if passed
                else
                f"ROE {roe:.2%} is below the minimum "
                f"of {self.minimum_roe:.2%}."
            ),
        )