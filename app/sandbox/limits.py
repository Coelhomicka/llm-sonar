from pydantic import BaseModel, Field


class SandboxLimits(BaseModel):
    timeout_seconds: int = Field(default=10, gt=0)
    memory_limit_mb: int = Field(default=256, gt=0)
