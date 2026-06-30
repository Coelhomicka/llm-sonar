import random

from app.model_lab.base import GeneratedCode, LocalCodeGenerator


class RandomGenerator(LocalCodeGenerator):
    def generate_code(self, prompt: str) -> GeneratedCode:
        candidates = [
            "def add(a, b):\n    return a + b\n",
            "def add(a, b):\n    return a - b\n",
            "def add(a, b):\n    raise NotImplementedError\n",
        ]
        return GeneratedCode(
            model_name="random-baseline",
            model_version="0.1.0",
            generator_type="random_baseline",
            code=random.choice(candidates),  # noqa: S311 - intentional non-cryptographic baseline.
        )
