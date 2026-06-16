from fastapi import APIRouter

from backend.app.schemas.gamification import ScoreRequest, ScoreResponse
from ecolens.gamification.points import calculate_points

router = APIRouter()


@router.post("/score", response_model=ScoreResponse)
def score_action(payload: ScoreRequest) -> ScoreResponse:
    result = calculate_points(
        category=payload.category,
        confidence=payload.confidence,
        verified_by_user=payload.verified_by_user,
    )
    return ScoreResponse(**result)
