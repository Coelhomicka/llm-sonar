import json
import subprocess
from pathlib import Path

from app.analyzers.base import Analyzer, AnalyzerResult


class BanditAnalyzer(Analyzer):
    def analyze(self, code_path: Path) -> AnalyzerResult:
        completed = subprocess.run(
            ["bandit", "-q", "-f", "json", str(code_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        try:
            report = json.loads(completed.stdout or "{}")
        except json.JSONDecodeError:
            report = {"error": completed.stderr}
        count = len(report.get("results", [])) if isinstance(report, dict) else 0
        return AnalyzerResult(
            name="bandit",
            success=completed.returncode in (0, 1),
            issues_count=count,
            score=max(0, 100 - count * 20),
            raw_output=report,
        )
