from app.model_lab.baselines.template_generator import TemplateGenerator
from app.model_lab.evaluators.simple_metric_evaluator import SimpleMetricEvaluator


def test_template_generator_is_local_baseline():
    generated = TemplateGenerator().generate_code("add two numbers")
    assert generated.generator_type == "template_baseline"
    assert "def add" in generated.code


def test_simple_metric_evaluator_is_not_generative_judge():
    result = SimpleMetricEvaluator().evaluate_metrics(
        {"final_score": 91, "tests_total": 1, "tests_passed": 1}
    )
    assert result.risk_class == "low"
