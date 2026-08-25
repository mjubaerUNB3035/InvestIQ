from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class PERatioRule(ScreeningRule):

    def __init__(self, maximum_pe: float):
        self.maximum_pe = maximum_pe

    @property
    def name(self) -> str:
        return "P/E Ratio"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        pe = fundamentals.pe_ratio

        if pe is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.maximum_pe,
                message="P/E ratio is unavailable.",
            )

        passed = pe <= self.maximum_pe

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=pe,
            expected_value=self.maximum_pe,
            message=(
                f"P/E ratio {pe:.2f} is within the limit."
                if passed
                else
                f"P/E ratio {pe:.2f} exceeds the limit "
                f"of {self.maximum_pe:.2f}."
            ),
        )