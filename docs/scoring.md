# LLM Sonar Objective Scoring

The MVP score is transparent, deterministic, auditable, and ranges from 0 to 100.

```text
final_score =
  50% functional correctness
  20% maintainability
  15% security
  10% performance
   5% style
```

## Components

- **Functional correctness:** based on percentage of pytest tests passed. Syntax errors, runtime errors, and timeouts drive the pass rate toward zero and are recorded in the raw report.
- **Maintainability:** based on Radon complexity, code size, and lint issue penalties.
- **Security:** based on Bandit findings and future Sonar-like/Semgrep checks.
- **Performance:** based on execution time relative to the challenge timeout. Future versions may include measured memory usage.
- **Style:** based on lint/formatting issues.

The formula is intentionally simple in v0.1. Dataset exports preserve raw metrics so future releases can recalculate scores or train a from-scratch evaluator model.
