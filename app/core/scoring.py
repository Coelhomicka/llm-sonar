from pydantic import BaseModel, Field


class ScoreInput(BaseModel):
    test_success_rate: float = Field(ge=0, le=1)
    lint_issues: int = Field(ge=0)
    security_issues: int = Field(ge=0)
    complexity_score: float = Field(ge=0, le=100)
    execution_time_ms: int = Field(ge=0)
    timeout_seconds: int = Field(gt=0)
    code_size_chars: int = Field(ge=0)


def clamp(value: float, minimum: float = 0.0, maximum: float = 100.0) -> float:
    return max(minimum, min(maximum, value))


def calculate_scores(data: ScoreInput) -> dict[str, float]:
    correctness = data.test_success_rate * 100
    lint_penalty = min(data.lint_issues * 4, 40)
    size_penalty = min(data.code_size_chars / 500, 20)
    maintainability = clamp((data.complexity_score * 0.7) + 30 - lint_penalty - size_penalty)
    security = clamp(100 - data.security_issues * 20)
    timeout_ms = data.timeout_seconds * 1000
    performance = clamp(100 - (data.execution_time_ms / timeout_ms) * 100) if timeout_ms else 0
    style = clamp(100 - data.lint_issues * 8)
    final_score = (
        correctness * 0.50
        + maintainability * 0.20
        + security * 0.15
        + performance * 0.10
        + style * 0.05
    )
    return {
        "correctness_score": round(correctness, 2),
        "maintainability_score": round(maintainability, 2),
        "security_score": round(security, 2),
        "performance_score": round(performance, 2),
        "style_score": round(style, 2),
        "final_score": round(clamp(final_score), 2),
    }
