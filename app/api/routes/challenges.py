from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.schemas.challenge import ChallengeCreate, ChallengeRead
from app.schemas.ranking import RankingRead
from app.schemas.submission import SubmissionCreate, SubmissionRead
from app.services import challenge_service, dataset_service, ranking_service, submission_service
from app.services.challenge_service import DuplicateChallengeSlugError

router = APIRouter(prefix="/challenges", tags=["challenges"])


@router.post("", response_model=ChallengeRead, status_code=201)
def create_challenge(data: ChallengeCreate, db: Session = Depends(get_db)):
    try:
        return challenge_service.create_challenge(db, data)
    except DuplicateChallengeSlugError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("", response_model=list[ChallengeRead])
def list_challenges(db: Session = Depends(get_db)):
    return challenge_service.list_challenges(db)


@router.get("/{challenge_id}", response_model=ChallengeRead)
def get_challenge(challenge_id: str, db: Session = Depends(get_db)):
    challenge = challenge_service.get_challenge(db, challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail="Challenge not found")
    return challenge


@router.post("/{challenge_id}/submissions", response_model=SubmissionRead, status_code=201)
def create_submission(challenge_id: str, data: SubmissionCreate, db: Session = Depends(get_db)):
    ensure_challenge_exists(db, challenge_id)
    return submission_service.create_submission(db, challenge_id, data)


@router.get("/{challenge_id}/submissions", response_model=list[SubmissionRead])
def list_submissions(challenge_id: str, db: Session = Depends(get_db)):
    ensure_challenge_exists(db, challenge_id)
    return submission_service.list_submissions(db, challenge_id)


@router.get("/{challenge_id}/ranking", response_model=RankingRead)
def ranking(challenge_id: str, db: Session = Depends(get_db)):
    ensure_challenge_exists(db, challenge_id)
    return ranking_service.get_ranking(db, challenge_id)


@router.get("/{challenge_id}/dataset")
def export_dataset(challenge_id: str, db: Session = Depends(get_db)):
    ensure_challenge_exists(db, challenge_id)
    return {
        "challenge_id": challenge_id,
        "items": dataset_service.export_submission_dataset_items(db, challenge_id),
    }


def ensure_challenge_exists(db: Session, challenge_id: str) -> None:
    if challenge_service.get_challenge(db, challenge_id) is None:
        raise HTTPException(status_code=404, detail="Challenge not found")
