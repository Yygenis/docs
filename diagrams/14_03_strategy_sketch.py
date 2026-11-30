from abc import ABC, abstractmethod

class PenaltyStrategy(ABC):
    @abstractmethod
    def calculate(self, overdue_days: int) -> float:
        pass

class FixedPenalty(PenaltyStrategy):
    def calculate(self, overdue_days: int) -> float:
        return 5.0 * overdue_days

class ProgressivePenalty(PenaltyStrategy):
    def calculate(self, overdue_days: int) -> float:
        return float(overdue_days * (overdue_days + 1))

class Loan:
    def __init__(self, strategy: PenaltyStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: PenaltyStrategy) -> None:
        self._strategy = strategy

    def get_penalty(self, overdue_days: int) -> float:
        return self._strategy.calculate(overdue_days)

loan = Loan(FixedPenalty())
print("Фіксований штраф за 3 дні:", loan.get_penalty(3))
loan.set_strategy(ProgressivePenalty())
print("Прогресивний штраф за 3 дні:", loan.get_penalty(3))
