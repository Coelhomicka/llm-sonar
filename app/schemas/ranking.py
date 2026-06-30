from pydantic import BaseModel


class RankingItem(BaseModel):
    position: int
    model_name: str
    model_version: str
    generator_type: str
    final_score: float
    tests_passed: int
    tests_total: int
    security_issues: int
    complexity_score: float


class RankingRead(BaseModel):
    challenge_id: str
    ranking: list[RankingItem]
