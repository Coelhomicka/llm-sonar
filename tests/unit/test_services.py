from app.db.models import EvaluationResult
from app.schemas.challenge import ChallengeCreate
from app.schemas.submission import SubmissionCreate
from app.services.challenge_service import create_challenge
from app.services.ranking_service import get_ranking
from app.services.submission_service import create_submission


def test_create_challenge_and_submission(db, challenge_payload):
    challenge = create_challenge(db, ChallengeCreate(**challenge_payload))
    submission = create_submission(
        db,
        challenge.id,
        SubmissionCreate(
            model_name="manual",
            model_version="manual",
            generator_type="manual",
            generated_code="def add(a,b): return a+b",
        ),
    )
    assert submission.challenge_id == challenge.id
    assert submission.generator_type == "manual"


def test_ranking_orders_by_score(db, challenge_payload):
    challenge = create_challenge(db, ChallengeCreate(**challenge_payload))
    low = create_submission(
        db,
        challenge.id,
        SubmissionCreate(
            model_name="low",
            model_version="0.1.0",
            generator_type="random_baseline",
            generated_code="def add(a,b): return a-b",
        ),
    )
    high = create_submission(
        db,
        challenge.id,
        SubmissionCreate(
            model_name="high",
            model_version="0.1.0",
            generator_type="template_baseline",
            generated_code="def add(a,b): return a+b",
        ),
    )
    db.add(
        EvaluationResult(
            submission_id=low.id,
            final_score=50,
            performance_score=90,
            tests_passed=0,
            tests_total=1,
            security_issues=0,
            complexity_score=100,
        )
    )
    db.add(
        EvaluationResult(
            submission_id=high.id,
            final_score=90,
            performance_score=95,
            tests_passed=1,
            tests_total=1,
            security_issues=0,
            complexity_score=100,
        )
    )
    db.commit()
    ranking = get_ranking(db, challenge.id)
    assert [item.model_name for item in ranking.ranking] == ["high", "low"]
    assert ranking.ranking[0].generator_type == "template_baseline"
