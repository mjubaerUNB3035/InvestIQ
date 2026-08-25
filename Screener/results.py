from dataclasses import dataclass


@dataclass
class RuleResult:
    rule_name: str
    passed: bool
    actual_value: float | None
    expected_value: float | None
    message: str


@dataclass
class ScreeningResult:
    symbol: str
    passed: bool
    score: float
    rules: list[RuleResult]