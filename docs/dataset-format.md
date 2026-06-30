# LLM Sonar Dataset Format

LLM Sonar exports objective evaluation records for future model training. These records are generated from tests, static analysis, and scoring metrics—not from external LLM judges.

## JSONL fields

```json
{
  "challenge_id": "uuid",
  "prompt": "Create a function add(a: int, b: int) -> int",
  "language": "python",
  "generated_code": "def add(a, b): return a + b",
  "model_name": "template-baseline",
  "model_version": "0.1.0",
  "generator_type": "template_baseline",
  "tests_passed": 2,
  "tests_total": 2,
  "test_success_rate": 1.0,
  "execution_time_ms": 120,
  "memory_used_mb": 0,
  "lint_issues": 0,
  "security_issues": 0,
  "complexity_score": 100.0,
  "maintainability_score": 99.0,
  "performance_score": 95.0,
  "final_score": 96.5,
  "label": "correct_and_clean"
}
```

## Initial labels

- `syntax_error`
- `runtime_error`
- `failed_tests`
- `partially_correct`
- `correct_with_quality_issues`
- `correct_and_clean`
- `security_risk`
- `timeout`

Use `POST /datasets/export` to write JSONL or CSV exports and `GET /datasets/exports` to list generated files.
