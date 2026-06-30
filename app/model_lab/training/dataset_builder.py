import csv
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.db.models import EvaluationResult, Submission

DATASET_FIELDS = [
    "challenge_id",
    "prompt",
    "language",
    "generated_code",
    "model_name",
    "model_version",
    "generator_type",
    "tests_passed",
    "tests_total",
    "test_success_rate",
    "execution_time_ms",
    "memory_used_mb",
    "lint_issues",
    "security_issues",
    "complexity_score",
    "maintainability_score",
    "performance_score",
    "final_score",
    "label",
]


def build_dataset_records(db: Session, challenge_id: str | None = None) -> list[dict[str, Any]]:
    query = db.query(Submission, EvaluationResult).join(
        EvaluationResult, EvaluationResult.submission_id == Submission.id
    )
    if challenge_id:
        query = query.filter(Submission.challenge_id == challenge_id)
    rows = query.order_by(Submission.created_at.asc()).all()
    return [build_record(submission, evaluation) for submission, evaluation in rows]


def build_record(submission: Submission, evaluation: EvaluationResult) -> dict[str, Any]:
    challenge = submission.challenge
    metrics = {
        "tests_passed": evaluation.tests_passed,
        "tests_total": evaluation.tests_total,
        "test_success_rate": evaluation.test_success_rate,
        "status": evaluation.status,
        "error_message": evaluation.error_message,
        "security_issues": evaluation.security_issues,
        "lint_issues": evaluation.lint_issues,
        "final_score": evaluation.final_score,
    }
    return {
        "challenge_id": challenge.id,
        "prompt": challenge.prompt,
        "language": challenge.language,
        "generated_code": submission.generated_code,
        "model_name": submission.model_name,
        "model_version": submission.model_version,
        "generator_type": submission.generator_type,
        "tests_passed": evaluation.tests_passed,
        "tests_total": evaluation.tests_total,
        "test_success_rate": evaluation.test_success_rate,
        "execution_time_ms": evaluation.execution_time_ms,
        "memory_used_mb": evaluation.memory_used_mb,
        "lint_issues": evaluation.lint_issues,
        "security_issues": evaluation.security_issues,
        "complexity_score": evaluation.complexity_score,
        "maintainability_score": evaluation.maintainability_score,
        "performance_score": evaluation.performance_score,
        "final_score": evaluation.final_score,
        "label": infer_label(metrics),
    }


def infer_label(metrics: dict[str, Any]) -> str:
    error = str(metrics.get("error_message") or "").lower()
    if "syntax" in error:
        return "syntax_error"
    if "timeout" in error:
        return "timeout"
    if metrics.get("security_issues", 0) > 0:
        return "security_risk"
    tests_total = int(metrics.get("tests_total", 0) or 0)
    tests_passed = int(metrics.get("tests_passed", 0) or 0)
    if tests_total and tests_passed == 0:
        return "failed_tests"
    if tests_total and tests_passed < tests_total:
        return "partially_correct"
    if metrics.get("lint_issues", 0) > 0 or float(metrics.get("final_score", 0) or 0) < 90:
        return "correct_with_quality_issues"
    return "correct_and_clean"


def write_jsonl(records: Iterable[dict[str, Any]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_csv(records: Iterable[dict[str, Any]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=DATASET_FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field) for field in DATASET_FIELDS})
