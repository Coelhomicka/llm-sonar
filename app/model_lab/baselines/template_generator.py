from app.model_lab.base import GeneratedCode, LocalCodeGenerator


class TemplateGenerator(LocalCodeGenerator):
    def generate_code(self, prompt: str) -> GeneratedCode:
        return GeneratedCode(
            model_name="template-baseline",
            model_version="0.1.0",
            generator_type="template_baseline",
            code="def add(a: int, b: int) -> int:\n    return a + b\n",
        )
