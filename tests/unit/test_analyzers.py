from pathlib import Path

from app.analyzers.base import Analyzer, AnalyzerResult


class FakeAnalyzer(Analyzer):
    def analyze(self, code_path: Path) -> AnalyzerResult:
        return AnalyzerResult(name="fake", success=True, issues_count=0, score=100)


def test_analyzer_contract(tmp_path):
    result = FakeAnalyzer().analyze(tmp_path / "x.py")
    assert result.score == 100
