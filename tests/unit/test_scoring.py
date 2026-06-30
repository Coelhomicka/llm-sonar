from app.core.scoring import ScoreInput, calculate_scores


def test_calculate_score_bounds():
    scores = calculate_scores(
        ScoreInput(
            test_success_rate=1,
            lint_issues=0,
            security_issues=0,
            complexity_score=100,
            execution_time_ms=10,
            timeout_seconds=5,
            code_size_chars=50,
        )
    )
    assert 0 <= scores["final_score"] <= 100
    assert scores["final_score"] > 90
