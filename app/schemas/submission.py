from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

GeneratorType = Literal["manual", "template_baseline", "random_baseline", "from_scratch_model"]


class SubmissionCreate(BaseModel):
    model_name: str
    model_version: str = "manual"
    generator_type: GeneratorType = "manual"
    generated_code: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class SubmissionRead(BaseModel):
    id: str
    challenge_id: str
    model_name: str
    model_version: str
    generator_type: str
    generated_code: str
    metadata: dict[str, Any] = Field(default_factory=dict, validation_alias="submission_metadata")
    created_at: datetime

    model_config = {"from_attributes": True}
