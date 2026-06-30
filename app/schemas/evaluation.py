from datetime import datetime
from typing import Any

from pydantic import BaseModel


class EvaluationRead(BaseModel):
    id: str
    submission_id: str
    tests_passed: int
    tests_total: int
    test_success_rate: float
    execution_time_ms: int
    memory_used_mb: int
    lint_issues: int
    security_issues: int
    complexity_score: float
    maintainability_score: float
    performance_score: float
    final_score: float
    status: str
    error_message: str | None
    raw_report: dict[str, Any]
    created_at: datetime

    model_config = {"from_attributes": True}
