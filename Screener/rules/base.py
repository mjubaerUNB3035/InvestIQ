from abc import ABC, abstractmethod

from Model.company_fundamentals import CompanyFundamentals
from Model.stock import Stock
from Screener.results import RuleResult


class ScreeningRule(ABC):
    """
    Base class for every screening indicator.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def evaluate(
        self,
        stock: Stock,
        fundamentals: CompanyFundamentals,
    ) -> RuleResult:
        pass