from fastapi import APIRouter, File, UploadFile

from backend.app.schemas.classification import ClassificationResponse
from ecolens.cv.classifier import classify_image_bytes

router = APIRouter()


@router.post("/classify", response_model=ClassificationResponse)
async def classify_waste(file: UploadFile = File(...)) -> ClassificationResponse:
    image_bytes = await file.read()
    result = classify_image_bytes(image_bytes=image_bytes, filename=file.filename)
    return ClassificationResponse(**result)
