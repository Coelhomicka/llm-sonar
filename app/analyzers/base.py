from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field


class AnalyzerResult(BaseModel):
    name: str
    success: bool
    issues_count: int = Field(ge=0)
    score: float = Field(ge=0, le=100)
    raw_output: dict[str, Any] | str | None = None


class Analyzer(ABC):
    @abstractmethod
    def analyze(self, code_path: Path) -> AnalyzerResult:
        raise NotImplementedError
