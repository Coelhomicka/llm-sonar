from app.model_lab.base import GeneratedCode, LocalCodeGenerator


class RuleBasedGenerator(LocalCodeGenerator):
    def generate_code(self, prompt: str) -> GeneratedCode:
        if "add" in prompt.lower() or "sum" in prompt.lower():
            code = "def add(a: int, b: int) -> int:\n    return a + b\n"
        else:
            code = "# Manual implementation required for this challenge.\n"
        return GeneratedCode(
            model_name="rule-based-baseline",
            model_version="0.1.0",
            generator_type="template_baseline",
            code=code,
        )
