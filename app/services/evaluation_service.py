import tempfile
from pathlib import Path

from sqlalchemy.orm import Session

from app.analyzers.bandit_analyzer import BanditAnalyzer
from app.analyzers.radon_analyzer import RadonAnalyzer
from app.analyzers.ruff_analyzer import RuffAnalyzer
from app.core.config import settings
from app.core.scoring import ScoreInput, calculate_scores
from app.db.models import EvaluationResult, Submission
from app.sandbox.docker_runner import DockerPytestRunner
from app.sandbox.limits import SandboxLimits
from app.sandbox.runner import SandboxResult, SandboxUnavailableError, UnsafeLocalPytestRunner


def evaluate_submission(db: Session, submission: Submission) -> EvaluationResult:
    challenge = submission.challenge
    limits = SandboxLimits(
        timeout_seconds=challenge.timeout_seconds, memory_limit_mb=challenge.memory_limit_mb
    )
    test_code = "\n".join(part for part in (challenge.public_tests, challenge.hidden_tests) if part)
    test_result = run_tests(submission.generated_code, test_code, limits)
    with tempfile.TemporaryDirectory(prefix="llm-sonar-analyze-") as tmp:
        code_path = Path(tmp) / "solution.py"
        code_path.write_text(submission.generated_code, encoding="utf-8")
        analyzer_results = [
            RuffAnalyzer().analyze(code_path),
            BanditAnalyzer().analyze(code_path),
            RadonAnalyzer().analyze(code_path),
        ]
    ruff, bandit, radon = analyzer_results
    total = test_result.tests_total or 1
    success_rate = test_result.tests_passed / total
    scores = calculate_scores(
        ScoreInput(
            test_success_rate=success_rate,
            lint_issues=ruff.issues_count,
            security_issues=bandit.issues_count,
            complexity_score=radon.score,
            execution_time_ms=test_result.execution_time_ms,
            timeout_seconds=challenge.timeout_seconds,
            code_size_chars=len(submission.generated_code),
        )
    )
    existing = submission.evaluation_result
    result = existing or EvaluationResult(submission_id=submission.id)
    result.tests_passed = test_result.tests_passed
    result.tests_total = test_result.tests_total
    result.test_success_rate = round(success_rate, 4)
    result.execution_time_ms = test_result.execution_time_ms
    result.memory_used_mb = 0
    result.lint_issues = ruff.issues_count
    result.security_issues = bandit.issues_count
    result.complexity_score = radon.score
    result.maintainability_score = scores["maintainability_score"]
    result.performance_score = scores["performance_score"]
    result.final_score = scores["final_score"]
    result.status = "completed" if test_result.error_message is None else "failed"
    result.error_message = test_result.error_message
    result.raw_report = {
        "tests": test_result.model_dump(),
        "analyzers": [item.model_dump() for item in analyzer_results],
        "scores": scores,
    }
    db.add(result)
    db.commit()
    db.refresh(result)
    return result


def run_tests(generated_code: str, test_code: str, limits: SandboxLimits) -> SandboxResult:
    if settings.use_docker_sandbox:
        return DockerPytestRunner().run(generated_code, test_code, limits)
    if not settings.allow_unsafe_local_runner:
        raise SandboxUnavailableError("Unsafe local runner is disabled")
    return UnsafeLocalPytestRunner().run(generated_code, test_code, limits)


def get_evaluation(db: Session, submission_id: str) -> EvaluationResult | None:
    return db.query(EvaluationResult).filter_by(submission_id=submission_id).one_or_none()
