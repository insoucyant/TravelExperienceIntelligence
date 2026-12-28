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

    currency: str | None = Field(
        default=None,
        pattern=r"[A-Z]{3}$",
    )

    price_basis: PriceBasis | None = None 

    # Language and accessibility 
    languages: list[str] | None = None
    walking_intensity: WalkingIntensity | None = None
    wheelchair_accessible: bool | None = None

    # Group attributes 
    group_type: GroupType | None = None 

    max_group_size: int | None = Field(
        default=None,
        gt=0,
        strict=True
    )

    # Quality indicators 
    rating: float | None = Field(
        default=None,
        ge=0,
        le=5,
    )

    review_count: int | None = Field(
        default=None,
        ge=0,
        strict=True,
    )

    # Data provenance
    source_type = SourceType
    source_reference: str | None = None


    @model_validator(mode="after")
    def validate_pricing(self) -> Self:
        """Ensure that available prices have a currency and pricing basis."""

        if self.price_amount is not None:
            if self.currency is None:
                raise ValueError(
                    "Currency is required when price_amount is provided."
                )

            if self.price_amount is None:
                raise ValueError(
                    "Price basis is required when price_amount is provided."
                )


        return self 