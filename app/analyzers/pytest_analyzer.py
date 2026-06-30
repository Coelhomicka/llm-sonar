from pathlib import Path

from app.analyzers.base import Analyzer, AnalyzerResult


class PytestAnalyzer(Analyzer):
    """Placeholder analyzer documenting pytest as an objective signal source.

    Test execution is performed by sandbox runners because submitted code must not run in the
    application process. This adapter exists to keep pytest aligned with the common analyzer model.
    """

    def analyze(self, code_path: Path) -> AnalyzerResult:
        return AnalyzerResult(
            name="pytest",
            success=True,
            issues_count=0,
            score=100,
            raw_output={"note": f"Tests are executed by sandbox runners for {code_path.name}."},
        )
