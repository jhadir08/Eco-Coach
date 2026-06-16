from pydantic import BaseModel, Field


class ImpactRequest(BaseModel):
    category: str
    kilograms: float = Field(..., gt=0)
    community_participation_rate: float = Field(default=0.5, ge=0, le=1)


class ImpactResponse(BaseModel):
    co2_kg_avoided: float
    trees_equivalent: float
    iiac: float
    explanation: str
