from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult
from Screener.rules.base import ScreeningRule


class MarketCapRule(ScreeningRule):

    def __init__(self, minimum_market_cap: float):
        self.minimum_market_cap = minimum_market_cap

    @property
    def name(self) -> str:
        return "Market Capitalization"

    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:

        market_cap = fundamentals.market_cap

        if market_cap is None:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                actual_value=None,
                expected_value=self.minimum_market_cap,
                message="Market capitalization is unavailable.",
            )

        passed = market_cap >= self.minimum_market_cap

        return RuleResult(
            rule_name=self.name,
            passed=passed,
            actual_value=market_cap,
            expected_value=self.minimum_market_cap,
            message=(
                f"Market cap ${market_cap:,.0f} "
                f"meets the minimum."
                if passed
                else
                f"Market cap ${market_cap:,.0f} is below "
                f"the minimum of "
                f"${self.minimum_market_cap:,.0f}."
            ),
        )