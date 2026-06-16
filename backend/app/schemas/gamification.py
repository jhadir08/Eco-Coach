from pydantic import BaseModel, Field


class ScoreRequest(BaseModel):
    category: str
    confidence: float = Field(..., ge=0, le=1)
    verified_by_user: bool = False


class ScoreResponse(BaseModel):
    points: int
    level_hint: str
    badge: str | None = None
