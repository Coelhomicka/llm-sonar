from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.sandbox.runner import SandboxUnavailableError
from app.schemas.evaluation import EvaluationRead
from app.services import evaluation_service, submission_service

router = APIRouter(prefix="/submissions", tags=["submissions"])


@router.post("/{submission_id}/evaluate", response_model=EvaluationRead)
def evaluate(submission_id: str, db: Session = Depends(get_db)):
    submission = submission_service.get_submission(db, submission_id)
    if submission is None:
        raise HTTPException(status_code=404, detail="Submission not found")
    try:
        return evaluation_service.evaluate_submission(db, submission)
    except SandboxUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@router.get("/{submission_id}/evaluation", response_model=EvaluationRead)
def get_evaluation(submission_id: str, db: Session = Depends(get_db)):
    result = evaluation_service.get_evaluation(db, submission_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Evaluation not found")
    return result
