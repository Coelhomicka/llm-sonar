from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.models import Challenge
from app.schemas.challenge import ChallengeCreate


class DuplicateChallengeSlugError(ValueError):
    pass


def create_challenge(db: Session, data: ChallengeCreate) -> Challenge:
    challenge = Challenge(**data.model_dump())
    db.add(challenge)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise DuplicateChallengeSlugError(f"Challenge slug already exists: {data.slug}") from exc
    db.refresh(challenge)
    return challenge


def list_challenges(db: Session) -> list[Challenge]:
    return list(db.query(Challenge).order_by(Challenge.created_at.desc()).all())


def get_challenge(db: Session, challenge_id: str) -> Challenge | None:
    return db.get(Challenge, challenge_id)
