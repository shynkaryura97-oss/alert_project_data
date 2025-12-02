from abc import ABC, abstractmethod
import pandas as pd


class BaseAlertRule(ABC):
    """Базовый класс для всех правил оповещения."""

    @abstractmethod
    def check(self, df: pd.DataFrame) -> list:
        """Проверяет DataFrame на соответствие правилу. Возвращает список алерт-событий."""
        pass