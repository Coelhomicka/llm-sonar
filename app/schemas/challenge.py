from datetime import datetime

from pydantic import BaseModel, Field, model_validator


class ChallengeCreate(BaseModel):
    title: str
    slug: str
    description: str
    language: str = "python"
    difficulty: str = "easy"
    prompt: str
    public_tests: str | None = None
    hidden_tests: str = ""
    test_code: str | None = Field(default=None, exclude=True)
    timeout_seconds: int = Field(default=10, gt=0)
    memory_limit_mb: int = Field(default=256, gt=0)

    @model_validator(mode="after")
    def support_legacy_test_code(self) -> "ChallengeCreate":
        if self.public_tests is None and self.test_code:
            self.public_tests = self.test_code
        if self.public_tests is None:
            raise ValueError("public_tests is required")
        return self


class ChallengeRead(BaseModel):
    id: str
    title: str
    slug: str
    description: str
    language: str
    difficulty: str
    prompt: str
    public_tests: str
    hidden_tests: str
    timeout_seconds: int
    memory_limit_mb: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
