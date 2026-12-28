import json
from decimal import Decimal

import pytest
from pydantic import ValidationError

from travel_experience_intelligence.schemas import (
    Experience,
    priceBasis,
    SourceType,
    WalkingIntensity,
)

@pytest.fixture
def valid_experience_data() -> dict:
    """Return a valid synthetic travel experience"""

    return{
        "experience_id": "E002",
        "title":  "Ancient Rome Electric Golf Cart Tour",
        "description": "Discover Roman history with minimal walking.",
        "destination": "Rome",
        "duration_minutes": 150,
        "price_amount": "90.00",
        "currency": "EUR",
        "price_basis": "per_person",
        "walking_intensity": "low",
        "languages": ["en"],
        "source_type": "synthetic",
    }