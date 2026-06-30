from pathlib import Path

from sqlalchemy.orm import Session

from app.model_lab.training.dataset_builder import build_dataset_records, write_csv, write_jsonl


def export_dataset(db: Session, output_path: Path, challenge_id: str | None = None) -> int:
    records = build_dataset_records(db, challenge_id)
    if output_path.suffix == ".csv":
        write_csv(records, output_path)
    else:
        write_jsonl(records, output_path)
    return len(records)
