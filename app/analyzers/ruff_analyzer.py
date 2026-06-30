import json
import subprocess
from pathlib import Path

from app.analyzers.base import Analyzer, AnalyzerResult


class RuffAnalyzer(Analyzer):
    def analyze(self, code_path: Path) -> AnalyzerResult:
        completed = subprocess.run(
            ["ruff", "check", "--output-format", "json", str(code_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        try:
            issues = json.loads(completed.stdout or "[]")
        except json.JSONDecodeError:
            issues = []
        count = len(issues)
        return AnalyzerResult(
            name="ruff",
            success=completed.returncode in (0, 1),
            issues_count=count,
            score=max(0, 100 - count * 5),
            raw_output=issues or completed.stderr,
        )
