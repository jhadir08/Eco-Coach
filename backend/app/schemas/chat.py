from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=3)
    district: str | None = None
    user_level: str = "beginner"


class ChatResponse(BaseModel):
    answer: str
    sources: list[str] = []
    needs_local_validation: bool = False
