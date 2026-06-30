# LLM Sonar Architecture

LLM Sonar is an objective benchmark pipeline, not an external LLM judge. The core flow is:

```text
Challenge Dataset
↓
Code Submissions
↓
Sandbox Runner
↓
Test Runner
↓
Static Analysis / Sonar-like Analysis
↓
Objective Scoring Engine
↓
Leaderboard
↓
Training Dataset Builder
↓
Future From-Scratch Evaluator Model
↓
Future From-Scratch Code Generator
```

Central principle: **Before creating the model that writes code, create the system that measures whether it writes code well.**

## Layers

- `app/api`: thin FastAPI routes for challenges, submissions, evaluations, rankings, and dataset exports.
- `app/services`: business workflows for persistence, evaluation, ranking, and exports.
- `app/db`: SQLAlchemy models and Alembic migrations.
- `app/analyzers`: deterministic adapters for Ruff, Bandit, Radon, and future Sonar-like tools.
- `app/sandbox`: isolated execution of submitted code.
- `app/model_lab`: local deterministic baselines, metric evaluators, and training dataset utilities for future from-scratch models.

LLM Sonar must not depend on external LLM APIs or generative judges to produce MVP scores.
