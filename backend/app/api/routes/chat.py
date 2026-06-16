from fastapi import APIRouter

from backend.app.schemas.chat import ChatRequest, ChatResponse
from ecolens.rag.assistant import answer_recycling_question

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(payload: ChatRequest) -> ChatResponse:
    result = answer_recycling_question(
        question=payload.question,
        district=payload.district,
        user_level=payload.user_level,
    )
    return ChatResponse(**result)
