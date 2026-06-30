from sqlalchemy.orm import Session

from app.db.models import EvaluationResult, Submission
from app.schemas.ranking import RankingItem, RankingRead


def get_ranking(db: Session, challenge_id: str) -> RankingRead:
    rows = (
        db.query(Submission, EvaluationResult)
        .join(EvaluationResult, EvaluationResult.submission_id == Submission.id)
        .filter(Submission.challenge_id == challenge_id)
        .order_by(EvaluationResult.final_score.desc())
        .all()
    )
    return RankingRead(
        challenge_id=challenge_id,
        ranking=[
            RankingItem(
                position=i,
                model_name=s.model_name,
                model_version=s.model_version,
                generator_type=s.generator_type,
                final_score=e.final_score,
                tests_passed=e.tests_passed,
                tests_total=e.tests_total,
                security_issues=e.security_issues,
                complexity_score=e.complexity_score,
            )
            for i, (s, e) in enumerate(rows, start=1)
        ],
    )
