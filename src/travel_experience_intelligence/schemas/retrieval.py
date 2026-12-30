from pydantic import BaseModel, Field

from travel_experience_intelligence.schemas.enums import RetrievalMethod

class RetrievalSignal(BaseModel):
    """Retrieval result produced by an individual retrieval method."""

    method: RetrievalMethod
    score: float | None = None 
    rank: int = Field(gt=0)
    evidence_ids: list[str] = Field(default_factory=list)


class RetrievalCandidate(BaseModel):
    """An experience retrieved for a particular traveler query."""

    query_id: str 
    experience_id: str 
    retrieval_signals: list[RetrievalSignal]

    fusion_score: float | None = None
    fusion_rank: int | None = Field(default=None, gt=0) 


