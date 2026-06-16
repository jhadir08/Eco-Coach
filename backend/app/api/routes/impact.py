from fastapi import APIRouter

from backend.app.schemas.impact import ImpactRequest, ImpactResponse
from ecolens.impact.calculator import calculate_environmental_impact

router = APIRouter()


@router.post("/impact", response_model=ImpactResponse)
def estimate_impact(payload: ImpactRequest) -> ImpactResponse:
    result = calculate_environmental_impact(
        category=payload.category,
        kilograms=payload.kilograms,
        community_participation_rate=payload.community_participation_rate,
    )
    return ImpactResponse(**result)
