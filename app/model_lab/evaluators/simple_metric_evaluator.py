from typing import Any

from app.model_lab.evaluators.base_evaluator import LocalMetricEvaluator, MetricEvaluation
from app.model_lab.training.dataset_builder import infer_label


class SimpleMetricEvaluator(LocalMetricEvaluator):
    """Deterministic baseline evaluator; not an LLM judge."""

    def evaluate_metrics(self, metrics: dict[str, Any]) -> MetricEvaluation:
        score = float(metrics.get("final_score", 0.0) or 0.0)
        if score >= 85:
            risk = "low"
        elif score >= 60:
            risk = "medium"
        else:
            risk = "high"
        return MetricEvaluation(
            predicted_score=score,
            risk_class=risk,
            failure_category=infer_label(metrics),
        )
