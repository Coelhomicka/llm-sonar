from pathlib import Path
from typing import Any
from uuid import uuid4

from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models import EvaluationResult, Submission
from app.model_lab.training.dataset_builder import build_dataset_records, write_csv, write_jsonl


def export_challenge_dataset(db: Session, challenge_id: str) -> list[dict[str, Any]]:
    return build_dataset_records(db, challenge_id)


def create_dataset_export(
    db: Session, export_format: str, challenge_id: str | None = None
) -> dict[str, Any]:
    records = build_dataset_records(db, challenge_id)
    suffix = "csv" if export_format == "csv" else "jsonl"
    filename = f"llm-sonar-export-{uuid4()}.{suffix}"
    output_path = Path(settings.dataset_export_dir) / filename
    if suffix == "csv":
        write_csv(records, output_path)
    else:
        write_jsonl(records, output_path)
    return {
        "filename": filename,
        "path": str(output_path),
        "format": suffix,
        "records_count": len(records),
    }


def list_dataset_exports() -> list[dict[str, Any]]:
    export_dir = Path(settings.dataset_export_dir)
    export_dir.mkdir(parents=True, exist_ok=True)
    return [
        {"filename": path.name, "path": str(path), "format": path.suffix.removeprefix(".")}
        for path in sorted(export_dir.glob("llm-sonar-export-*"))
    ]


def export_submission_dataset_items(db: Session, challenge_id: str) -> list[dict[str, Any]]:
    rows = (
        db.query(Submission, EvaluationResult)
        .outerjoin(EvaluationResult, EvaluationResult.submission_id == Submission.id)
        .filter(Submission.challenge_id == challenge_id)
        .order_by(Submission.created_at.asc())
        .all()
    )
    return [
        {
            "challenge_id": submission.challenge_id,
            "submission_id": submission.id,
            "model_name": submission.model_name,
            "model_version": submission.model_version,
            "generator_type": submission.generator_type,
            "generated_code": submission.generated_code,
            "metadata": submission.submission_metadata,
            "evaluation": evaluation.raw_report if evaluation else None,
            "final_score": evaluation.final_score if evaluation else None,
            "created_at": submission.created_at.isoformat() if submission.created_at else None,
        }
        for submission, evaluation in rows
    ]
