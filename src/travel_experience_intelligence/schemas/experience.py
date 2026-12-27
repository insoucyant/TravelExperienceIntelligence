from decimal import Decimal 
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from travel_experience_intelligence.schemas.enums import (
    GroupType,
    PriceBasic,
    SourceType,
    WalkingIntensity,
)

class Experience(BaseModel):
    """Represents an individual travel marketplace experience."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    # Identity and descriptive attributes 

    experience_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)