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

    # Geographic attributes
    destination: str = Field(min_length=1)
    country_code: str | None = Field(
        default=None,
        pattern=r"[A-Z]{2}",
    )

    # Semantic attributes
    category: str | None = None
    themes: list[str] | None = None
    attractions: list[str] | None = None
    activities: list[str] | None = None 

    # Duration 
    duration_minutes: int | None = Field(
        default=None,
        gt=0,
        strict=True,
    )

    # Pricing
    price_amount: Decimal | None = Field(
        default=None,
        ge=0,
        allow_inf_nan=False,
    )