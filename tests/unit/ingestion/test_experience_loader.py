import json
from pathlib import Path 

import pytest 

from travel_experience_intelligence.ingestion import load_experiences
from travel_experience_intelligence.schemas import Experience

@pytest.fixture
def valid_experience_data() -> dict:
    return {
        "experience_id": "E001",
        "title": "Colosseum Guided Walking Tour",
        "description": "Explore ancient Roman history.",
        "destination": "Rome",
        "duration_minutes": 180,
        "source_type": "synthetic",
    }

