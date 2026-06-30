# LLM Sonar Model Lab

`app/model_lab` is the local laboratory for deterministic baselines and future from-scratch models.

## What belongs here

- Rule-based generators.
- Template generators.
- Random baselines.
- Simple metric evaluators.
- Dataset builders and export utilities.
- Future from-scratch evaluator and code generator experiments.

## What does not belong here

- External LLM APIs.
- External generative judges.
- Hosted inference APIs as required dependencies.
- Pre-trained local LLMs as central MVP dependencies.

The MVP should remain objective: submitted code → tests → static analysis → metrics → score → dataset.
