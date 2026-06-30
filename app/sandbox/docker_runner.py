import subprocess
import tempfile
import time
from pathlib import Path

from app.core.config import settings
from app.sandbox.limits import SandboxLimits
from app.sandbox.runner import SandboxResult, SandboxUnavailableError, parse_junit_counts


class DockerPytestRunner:
    def run(self, generated_code: str, test_code: str, limits: SandboxLimits) -> SandboxResult:
        start = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix="llm-sonar-docker-") as tmp:
            workdir = Path(tmp)
            (workdir / "solution.py").write_text(generated_code, encoding="utf-8")
            (workdir / "test_solution.py").write_text(test_code, encoding="utf-8")
            workdir.chmod(0o777)
            report_path = workdir / "pytest-report.xml"
            command = [
                "docker",
                "run",
                "--rm",
                "--network",
                "none",
                "--memory",
                f"{limits.memory_limit_mb}m",
                "--cpus",
                "1",
                "--pids-limit",
                "128",
                "--cap-drop",
                "ALL",
                "--security-opt",
                "no-new-privileges",
                "--user",
                "65534:65534",
                "--tmpfs",
                "/tmp:rw,noexec,nosuid,size=64m",  # noqa: S108 - Docker tmpfs mount specification.
                "-v",
                f"{workdir}:/workspace:rw",
                "-w",
                "/workspace",
                settings.sandbox_image,
                "python",
                "-m",
                "pytest",
                "-q",
                "test_solution.py",
                "--junitxml=pytest-report.xml",
            ]
            try:
                completed = subprocess.run(
                    command,
                    capture_output=True,
                    text=True,
                    timeout=limits.timeout_seconds + 2,
                    check=False,
                )
            except FileNotFoundError as exc:
                raise SandboxUnavailableError("Docker executable was not found") from exc
            except subprocess.TimeoutExpired as exc:
                elapsed = int((time.perf_counter() - start) * 1000)
                return SandboxResult(
                    tests_passed=0,
                    tests_total=0,
                    success=False,
                    execution_time_ms=elapsed,
                    stdout=exc.stdout or "",
                    stderr=exc.stderr or "",
                    error_message="Docker sandbox timeout expired",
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
