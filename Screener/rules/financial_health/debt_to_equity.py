from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class DebtToEquityRule(ScreeningRule):

    def __init__(self, maximum_debt_to_equity: float):
        self.maximum_debt_to_equity = maximum_debt_to_equity

    @property
    def name(self) -> str:
        return "Debt to Equity"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        debt_to_equity = fundamentals.debt_to_equity

        if debt_to_equity is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.maximum_debt_to_equity,
                message="Debt-to-equity ratio is unavailable.",
            )

        passed = (
            debt_to_equity
            <= self.maximum_debt_to_equity
        )

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=debt_to_equity,
            expected_value=self.maximum_debt_to_equity,
            message=(
                f"Debt-to-equity {debt_to_equity:.2f} "
                f"is within the limit."
                if passed
                else
                f"Debt-to-equity {debt_to_equity:.2f} "
                f"exceeds the limit of "
                f"{self.maximum_debt_to_equity:.2f}."
            ),
        )