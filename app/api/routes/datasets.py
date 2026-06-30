from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.schemas.dataset import DatasetExportCreate, DatasetExportRead
from app.services import challenge_service, dataset_service

router = APIRouter(prefix="/datasets", tags=["datasets"])


@router.post("/export", response_model=DatasetExportRead, status_code=201)
def create_export(data: DatasetExportCreate, db: Session = Depends(get_db)):
    if data.challenge_id and challenge_service.get_challenge(db, data.challenge_id) is None:
        raise HTTPException(status_code=404, detail="Challenge not found")
    return dataset_service.create_dataset_export(db, data.format, data.challenge_id)


@router.get("/exports", response_model=list[DatasetExportRead])
def list_exports():
    return dataset_service.list_dataset_exports()
