from sqlalchemy.orm import Session

from app.db.models import Submission
from app.schemas.submission import SubmissionCreate


def create_submission(db: Session, challenge_id: str, data: SubmissionCreate) -> Submission:
    payload = data.model_dump(exclude={"metadata"})
    submission = Submission(challenge_id=challenge_id, submission_metadata=data.metadata, **payload)
    db.add(submission)
    db.commit()
    db.refresh(submission)
    return submission


def list_submissions(db: Session, challenge_id: str) -> list[Submission]:
    return list(db.query(Submission).filter_by(challenge_id=challenge_id).all())


def get_submission(db: Session, submission_id: str) -> Submission | None:
    return db.get(Submission, submission_id)
