import json
import subprocess
from pathlib import Path

from app.analyzers.base import Analyzer, AnalyzerResult


class RadonAnalyzer(Analyzer):
    def analyze(self, code_path: Path) -> AnalyzerResult:
        completed = subprocess.run(
            ["radon", "cc", "-j", str(code_path)], capture_output=True, text=True, check=False
        )
        try:
            report = json.loads(completed.stdout or "{}")
        except json.JSONDecodeError:
            report = {}
        blocks = next(iter(report.values()), []) if report else []
        average = sum(item.get("complexity", 1) for item in blocks) / max(len(blocks), 1)
        score = max(0, 100 - (average - 1) * 10)
        return AnalyzerResult(
            name="radon",
            success=completed.returncode == 0,
            issues_count=sum(1 for item in blocks if item.get("complexity", 1) > 10),
            score=round(score, 2),
            raw_output=report,
        )
