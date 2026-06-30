import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from pydantic import BaseModel

from app.sandbox.limits import SandboxLimits


class SandboxUnavailableError(RuntimeError):
    """Raised when the configured sandbox cannot run safely."""


class SandboxResult(BaseModel):
    tests_passed: int
    tests_total: int
    success: bool
    execution_time_ms: int
    stdout: str
    stderr: str
    error_message: str | None = None


class UnsafeLocalPytestRunner:
    """Development-only pytest runner. Never use it for untrusted code."""

    def run(self, generated_code: str, test_code: str, limits: SandboxLimits) -> SandboxResult:
        start = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix="llm-sonar-local-") as tmp:
            workdir = Path(tmp)
            (workdir / "solution.py").write_text(generated_code, encoding="utf-8")
            (workdir / "test_solution.py").write_text(test_code, encoding="utf-8")
            report_path = workdir / "pytest-report.xml"
            try:
                completed = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "pytest",
                        "-q",
                        "test_solution.py",
                        f"--junitxml={report_path}",
                    ],
                    cwd=workdir,
                    capture_output=True,
                    text=True,
                    timeout=limits.timeout_seconds,
                    check=False,
                )
                elapsed = int((time.perf_counter() - start) * 1000)
                passed, total = parse_junit_counts(report_path)
                return SandboxResult(
                    tests_passed=passed,
                    tests_total=total,
                    success=completed.returncode == 0,
                    execution_time_ms=elapsed,
                    stdout=completed.stdout,
                    stderr=completed.stderr,
                )
            except subprocess.TimeoutExpired as exc:
                elapsed = int((time.perf_counter() - start) * 1000)
                return SandboxResult(
                    tests_passed=0,
                    tests_total=0,
                    success=False,
                    execution_time_ms=elapsed,
                    stdout=exc.stdout or "",
                    stderr=exc.stderr or "",
                    error_message="Timeout expired",
                )


LocalPytestRunner = UnsafeLocalPytestRunner


def parse_junit_counts(report_path: Path) -> tuple[int, int]:
    if not report_path.exists():
        return 0, 0
    root = ET.parse(report_path).getroot()  # noqa: S314 - report is generated locally by pytest.
    if root.tag == "testsuite":
        suites = [root]
    else:
        suites = list(root.findall("testsuite"))
    tests = sum(int(suite.attrib.get("tests", "0")) for suite in suites)
    failures = sum(int(suite.attrib.get("failures", "0")) for suite in suites)
    errors = sum(int(suite.attrib.get("errors", "0")) for suite in suites)
    skipped = sum(int(suite.attrib.get("skipped", "0")) for suite in suites)
    passed = max(0, tests - failures - errors - skipped)
    return passed, tests
