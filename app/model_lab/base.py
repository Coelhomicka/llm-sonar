from abc import ABC, abstractmethod

from pydantic import BaseModel


class GeneratedCode(BaseModel):
    model_name: str
    model_version: str = "0.1.0"
    generator_type: str
    code: str


class LocalCodeGenerator(ABC):
    """Base contract for local baselines and future from-scratch code generators."""

    @abstractmethod
    def generate_code(self, prompt: str) -> GeneratedCode:
        raise NotImplementedError
