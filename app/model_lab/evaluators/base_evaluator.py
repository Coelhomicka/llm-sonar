from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel


class MetricEvaluation(BaseModel):
    predicted_score: float
    risk_class: str
    failure_category: str | None = None


class LocalMetricEvaluator(ABC):
    """Base for future from-scratch evaluators trained on objective LLM Sonar data."""

    @abstractmethod
    def evaluate_metrics(self, metrics: dict[str, Any]) -> MetricEvaluation:
        raise NotImplementedError
