from pydantic import BaseModel, Field


class ClassificationResponse(BaseModel):
    category: str = Field(..., examples=["plastic"])
    confidence: float = Field(..., ge=0, le=1)
    needs_review: bool
    message: str
    alternatives: list[str] = []
