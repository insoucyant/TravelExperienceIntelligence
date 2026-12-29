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

def test_load_valid_experiences(tmp_path, valid_experience_data):
    file_path = tmp_path / "experiences.jsonl"

    second_experience = {
        **valid_experience_data,
        "experience_id": "E002",
    }

    file_path.write_text(
        json.dumps(valid_experience_data)
        + "\n"
        + json.dumps(second_experience),
        encoding="utf-8",
    )

    experiences = load_experiences(file_path)

    assert len(experiences) == 2
    assert isinstance(experiences[0], Experience)
    assert experiences[0].experience_id == "E001"
    assert experiences[1].experience_id == "E002"

    