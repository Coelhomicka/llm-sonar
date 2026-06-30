from typing import Literal

from pydantic import BaseModel


class DatasetExportCreate(BaseModel):
    challenge_id: str | None = None
    format: Literal["jsonl", "csv"] = "jsonl"


class DatasetExportRead(BaseModel):
    filename: str
    path: str
    format: str
    records_count: int | None = None
